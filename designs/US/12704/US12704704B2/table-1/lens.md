# Dry microscope objective for scanning, 10x, NA 0.95, with its own image at 200 mm

- lens: US12704704B2/table-1
- source: US12704704B2
- example: Table 1 in text.md, objective 2 of Fig. 2
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.1
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Carl Zeiss Microscopy for scanning whole slides, from the patent
"Finity-corrected microscope objective for scanning applications". It makes a real image without a
tube lens and joins a small magnification of 10 with a large numerical aperture of 0.95.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 59.61 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.95 on the side of the specimen.
- Field: image heights up to 0.8.
- Image plane: the specimen, at the back of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.979 | 4.063 | 1.638 / 42.41 |  |
| 2 | -26.122 | 5.351 | 1.488 / 70.41 |  |
| 3 | -62.246 | 20.317 | air |  |
| 4 | 20.872 | 6.694 | 2.003 / 28.27 |  |
| 5 | 14.366 | 12.936 | air |  |
| 6 | -18.113 | 1.625 | 1.613 / 44.50 |  |
| 7 | 35.512 | 10.746 | 1.569 / 71.34 |  |
| 8 | -26.862 | 0.888 | air |  |
| 9 | 213.454 | 1.474 | 1.558 / 54.01 |  |
| 10 | 33.083 | 10.658 | 1.728 / 28.53 |  |
| 11 | -222.471 | 0.557 | air |  |
| 12 | 142.402 | 14.9 | 1.569 / 71.34 |  |
| 13 | -27.102 | 1 | 1.613 / 44.49 |  |
| 14 | -53.143 | 0.433 | air |  |
| 15 | 107.303 | 12.568 | 1.497 / 81.55 |  |
| 16 | -27.221 | 1 | 1.638 / 42.41 |  |
| 17 | -112.216 | 0.962 | air |  |
| 18 | 23.244 | 10.344 | 1.569 / 71.34 |  |
| 19 | -1231.237 | 1 | 1.855 / 24.80 |  |
| 20 | 19.168 | 5.698 | 1.569 / 71.34 |  |
| 21 | 74.601 | 0.206 | air |  |
| 22 | 12.168 | 7.337 | 1.755 / 52.32 |  |
| 23 | 10.368 | 2.766 | air |  |
| 24 | 8.315 | 5.582 | 1.883 / 40.76 |  |
| 25 | 11.242 | 1.096 | air | front lens of the objective |
| 26 | infinity | 0.188 | 1.523 / 54.52 | cover glass |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification, camera to specimen |  | -0.1 |  | 0.0004 | printed | text |
| bf | paraxial image distance from the front of the cover glass, in glass |  | 0.188 | mm | 0.01 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of three lenses (surfaces 12, 18 and 20) is printed 1.659 with the
  Abbe number 71.34. It is taken as 1.569, the index printed with the same Abbe number at surface 7.
  Only so do the printed magnification of 10 and the place of the specimen follow, and the light on
  the axis meets within 0.3 waves at NA 0.95.
- The distance of 1.096 mm is the one from the lens to the cover glass: the printed length of 140.39
  mm from the specimen to the last lens is the sum of all thicknesses, 1.096 mm and the cover glass
  of 0.188 mm.
- **Doubtful values:** `bf` is printed 0.188, calculated 0.1925 for rays near the axis; the best
  focus at full aperture is at 0.188.
- The table is printed from the side of the camera to the specimen, and so it is here.
- The table was read by an AI from the text of the patent and traced before it was taken.
