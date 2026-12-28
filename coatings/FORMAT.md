# Format of the coating files

One folder per coating, below the source it comes from, laid out like `designs/`:

```
coatings/US/8693/US8693089B2/source.md            the source: number, owner, link, rights
coatings/US/8693/US8693089B2/text.md              its text, if it may be copied
coatings/US/8693/US8693089B2/table-1/coating.md   the coating
coatings/US/8693/US8693089B2/table-1/response.csv what the coating does to light
coatings/materials/NAME.csv                       index of a material by wavelength
```

**A simulator needs only one of two things:** `response.csv` if it takes tables, or the layer table and the
material files if it calculates layers itself.

## response.csv

Lines that start with `#` are comments. The columns are
`side,nm,degrees,Rs,Rp,Ts,Tp,rs,rp,ts,tp`.

- `side`: `front` is light that comes from the side of layer 1 (the air), `back` is light from the glass.
- `nm`: wavelength in vacuum. `degrees`: the angle to the normal, in the material the light comes from.
- `Rs`, `Rp`, `Ts`, `Tp`: reflected and transmitted part of the power, 0 to 1. s light swings across the
  plane of incidence, p light within it. For ordinary light take the mean of the two.
- `rs`, `rp`, `ts`, `tp`: phases in degrees, of the first surface of the stack for reflection, and from the
  first to the last surface for transmission.

Phases are for fields that go as exp(-iwt). s points the same way for all three rays, and p is
(direction of the ray) x s for each. So straight on, r of p is minus r of s. The square of an amplitude is the power.
At total reflection `Ts` and `Tp` are 0, and `ts` and `tp` are written as 0. Only the coated surface is counted, not the back of a plate.

The table is calculated from the layers. It is never a measurement.

## coating.md

The header has these keys, in this order: `coating`, `source`, `example`, `type`, `layers`, `in_front`,
`behind`, `range_nm`, `angles_deg`, `step_nm`, `confidence`, `reading`. `in_front` and `behind` are the air
and the glass, as a plain index or a material. The range, angles and step are those of `response.csv`.

Then these sections:

- **Description**: what the coating is and what it is good for.
- **Layers**: one table, from the air to the glass, with the columns `layer`, `material`, `index`,
  `thickness_nm`, `printed`. The material is a file in `coatings/materials` or a plain index. The thickness is
  the real one in nm. `index` and `printed` are what the source says, for people; programs don't need them.
- **Materials**: where the index comes from, and what had to be assumed.
- **Expected results**: every printed value that was compared. See below.
- **Confidence**: high, medium or low, and why.
- **Notes**: doubts and leftovers, if any.

## Expected results

| column | meaning |
|---|---|
| quantity | `R` or `T` in %, or `phase` in degrees |
| over | `at` one wavelength, or `average`, `maximum`, `minimum` over a range |
| nm, degrees | one value or a range such as `420-680` |
| light | `s`, `p` or their `mean`; `s-p` for the phase of s minus the phase of p, from 0 to 360 |
| behind | another glass than in the header, if the source prints values for several |
| match | `equal`, `at most` or `at least` |
| tolerance | how far off still counts as a match: for a plot, how well it can be read |
| evidence | `printed` or `plot` |

A value that misses stays in the table, and the file says why. A tolerance is not widened to make it pass.

## Thickness and index

Patents often print the optical thickness as a part of the wavelength. The thickness in nm is
that part x wavelength / index. Many print one index per material. It is taken at the design wavelength, and
the change with color comes from a measured film of the same material, multiplied by a constant to
go through the printed index.

## Check

`python tools/coatings.py` calculates every coating and compares it with the expected results.
`python tools/coatings.py --write` writes `response.csv` again. It needs numpy.
