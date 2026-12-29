# Mirror lens for image intensifiers, 460 mm, F/1.28

- lens: US4128305A/example-1
- source: US4128305A
- example: the only example, table of figure 2, in text.md
- type: telescope, mirrors and lenses
- elements: 9
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 460
- f_number: 1.2835
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast telephoto lens with mirrors for night vision tubes with an S-20 cathode, by the US Air
Force. Two large ring lenses correct a main mirror that is the silvered back of a third lens. A
small mirror in the middle sends the light back through three small lenses and two plates. All
surfaces are spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.2835 (focal length divided by entrance pupil diameter).
- Half field: 5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 831.43598 | 43.5102 | 1.62041 / 60.33 | A, patent surface R1 |
| 2 | sphere | -1030.62024 | 57.912 | air | A, patent surface R2 |
| 3 | sphere | -910.40204 | 23.4696 | 1.61310 / 44.34 | B, patent surface R3 |
| 4 | sphere | 5421.12962 | 191.1096 | air | B, patent surface R4 |
| 5 | sphere | -547.80434 | 20.6502 | 1.53113 / 62.15 | C, patent surface R5 |
| 6 | sphere | -931.8752 | -20.6502 | mirror | C, mirror on its back, patent surface R6 |
| 7 | sphere | -547.80434 | -200.3552 | air | C, patent surface R7 |
| 8 | sphere | -8439.24398 | 133.4008 | mirror | D, mirror on its front side, patent surface R9 |
| 9 | sphere | 241.98072 | 20.6248 | 1.62096 / 35.90 | E, patent surface R10 |
| 10 | sphere | 148.6916 | 19.6342 | 1.61484 / 51.16 | E and F touch, patent surface R11 |
| 11 | sphere | 186.7281 | 4.5974 | air | F, patent surface R13 |
| 12 | sphere | 137.80008 | 30.4292 | 1.62041 / 60.33 | G, patent surface R14 |
| 13 | sphere | 1697.04258 | 27.4066 | air | G, patent surface R15 |
| 14 | sphere | infinity | 3.175 | 1.51680 / 64.17 | plate H, patent surface R16 |
| 15 | sphere | infinity | 6.0452 | air | plate H, patent surface R17 |
| 16 | sphere | infinity | 3.175 | 1.51680 / 64.17 | plate I, patent surface R18 |
| 17 | sphere | infinity | 1.309166 | air | plate I, patent surface R19 |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number. A mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 460 | mm | 1.84 | printed | text below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The patent prints radii without signs. The signs come from the shapes in the claims (double
  convex, double concave, negative meniscus concave to the front, and so on). With them the focal
  length agrees with the printed one.
- The small mirror D is a plano-convex piece of glass with the mirror on its curved side. The light
  does not go through the glass, so its flat back (R8) and its index are left out. If the light went
  through it, the focal length would not fit.
- The printed 2.231 in (S1) is in front of the first lens and not used.
- The patent also gives: middle of the aperture blocked 32.8 %, distortion 0.76 %, T-number 1.9792.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.7 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
