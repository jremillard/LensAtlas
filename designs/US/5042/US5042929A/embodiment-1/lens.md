# Projection lens for a liquid crystal light valve, 54.3 mm, F/2.4

- lens: US5042929A/embodiment-1
- source: US5042929A
- example: first embodiment, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 54.3
- f_number: 2.4
- wavelength_um: 0.5461
- reading: AI

## Description

A wide-angle lens for projecting the picture of a liquid crystal panel (light valve) on a screen, by
Matsushita (Panasonic). A retrofocus front group leaves room for a folding mirror. A thin aspheric
plastic lens near the panel corrects distortion and lets the light meet the panel nearly at right
angles. The table runs from the screen to the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 923.8 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.372 | 6.5 | 1.7293 / 38.0 |  |
| 2 | 368.524 | 0.3 | air |  |
| 3 | 66.827 | 3 | 1.51815 / 64.1 |  |
| 4 | 22.274 | 35 | air |  |
| 5 | 43.546 | 12 | 1.69644 / 36.1 |  |
| 6 | -43.546 | 2.92 | air |  |
| 7 | -34.786 | 3 | 1.69389 / 56.9 |  |
| 8 | 47.625 | 5.7 | air |  |
| 9 | -95.347 | 6.5 | 1.62542 / 56.9 |  |
| 10 | -36.347 | 0.3 | air |  |
| 11 | 464.326 | 7.5 | 1.68066 / 55.5 |  |
| 12 | -69.785 | 51.9 | air |  |
| 13 | 333.333 | 9.8 | 1.49373 / 57.2 | asphere |
| 14 | 163.934 | 4.5 | air | asphere |
| 15 | infinity | 1.8 | 1.50 | front glass of the light valve |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -650.095 | -7.32271E-07 | 7.32634E-11 | -6.83865E-14 | -2.26308E-19 |
| 14 | 11.3124 | -1.74325E-06 | -1.24408E-09 | -1.89063E-13 | 1.87837E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.3 | mm | 0.2 | printed | first embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has a flat mirror as surface 13 between the front group and the rear lens, only to fold
  the path. It is left out here, and its two distances (26.5 and 25.4) are added. So the surfaces
  after it have a number lower by one than in the patent.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, the panel. The patent speaks of a panel of 2.8 inches and a screen of 40 inches,
  which is close to this.
- The table was read by an AI from the text of the patent and traced before it was taken.
