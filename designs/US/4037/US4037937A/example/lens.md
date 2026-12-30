# Copying lens, 12 elements, 100 to 161.898 mm

- lens: US4037937A/example
- source: US4037937A
- example: Example in text.md
- type: copying lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 100 to 161.898
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens with variable magnification by Canon, from the patent "Variable magnification lens
system using symmetric lens of variable focal length". It is a mirror image of itself. The two outer
groups stand still in the barrel, the two inner ones move symmetrically and change the focal length.
The whole lens moves too, so original and copy can stay where they are.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d6 | d12 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 100 | 92.384 | 17.93378 | 1.088785 | 1.088785 | 17.93378 | 486.9035 |
| 2 | 125.66969 | 138.88 | 10.67783 | 8.344735 | 8.344735 | 10.67783 | 440.408 |
| 3 | 161.89796 | 289.644 | 3.42188 | 15.600685 | 15.600685 | 3.42188 | 289.644 |
| 4 | 125.66969 | 440.405 | 10.67783 | 8.344735 | 8.344735 | 10.67783 | 138.8804 |
| 5 | 100 | 486.9 | 17.93378 | 1.088785 | 1.088785 | 17.93378 | 92.3842 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.35861 | 2.10601 | 1.6236 / 46.9 | element 1 |
| 2 | 68.40033 | 5.75499 | air |  |
| 3 | -55.76736 | 0.99857 | 1.55957 / 61.2 | element 2 |
| 4 | 35.21118 | 1.30032 | air |  |
| 5 | 38.29087 | 3.64275 | 1.53269 / 45.9 | element 3 |
| 6 | 316.18198 | d6 | air |  |
| 7 | infinity | 2.59752 | 1.69346 / 53.3 | element 4 |
| 8 | -52.4948 | 0.02489 | air |  |
| 9 | -556.98922 | 0.76526 | 1.66691 / 33 | element 5 |
| 10 | 55.4034 | 0.90213 | air |  |
| 11 | 62.87554 | 1.80738 | 1.66986 / 57.4 | element 6 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | infinity | 1.80738 | 1.66986 / 57.4 | element 7 |
| 15 | -62.87554 | 0.90213 | air |  |
| 16 | -55.4034 | 0.76526 | 1.66691 / 33 | element 8 |
| 17 | 556.98922 | 0.02489 | air |  |
| 18 | 52.4948 | 2.59752 | 1.69346 / 53.3 | element 9 |
| 19 | infinity | d19 | air |  |
| 20 | -316.18198 | 3.64275 | 1.53269 / 45.9 | element 10 |
| 21 | -38.29087 | 1.30032 | air |  |
| 22 | -35.21118 | 0.99857 | 1.55957 / 61.2 | element 11 |
| 23 | 55.76736 | 5.75499 | air |  |
| 24 | -68.40033 | 2.10601 | 1.6236 / 46.9 | element 12 |
| 25 | -45.35861 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Example in text.md |
| f_2 | focal length | position 2 | 125.66969 | mm | 0.503 | printed | Example in text.md |
| f_3 | focal length | position 3 | 161.89796 | mm | 0.648 | printed | Example in text.md |
| f_4 | focal length | position 4 | 125.66969 | mm | 0.503 | printed | Example in text.md |
| f_5 | focal length | position 5 | 100 | mm | 0.4 | printed | Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm has no row in the table. The claims put it at the central plane of the symmetric
  lens, so the space behind surface 12 (2.17757, 16.68947 and 31.20137) is given in two
  equal halves, with the stop as surface 13 between them.
- The spaces 6 and 19 are printed for three focal lengths. The middle space (12 and 13) is not
  printed. It is calculated here from the focal lengths; the stationary outer groups then
  keep their distance (space 6 plus space 12 is 19.02256 in all three cases).
- The object and image distances follow from the printed distance of 657.13 between object and film.
  The third position then gives a magnification of exactly -1. The other two focal lengths are used
  twice, for enlarging and for reducing, with the whole lens moved.
- The printed distances of the principal points (14.814, 13.250 and 9.541) are met.
- The patent gives no F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
