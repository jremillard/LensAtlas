# Microscope objective for phase contrast 10x/0.45, 20 mm, with its tube lens

- lens: US6317261B1/example-6
- source: US6317261B1
- example: Sixth embodiment, Table 1, in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -10
- numerical_aperture: 0.45
- wavelength_um: 0.5876
- reading: AI

## Description

A Nikon objective of high aperture for phase contrast microscopes, with the tube lens and prism
behind it. A ring inside the objective dims the direct light and delays it, so that clear cells
become visible.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.17 from surface 1, in a medium 1.5222.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.45.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.2 | air | back of the cover glass |
| 2 | -10.059 | 13.29 | 1.8041/46.54 |  |
| 3 | -13.053 | 0.3 | air |  |
| 4 | 23.466 | 4.5 | 1.4978/82.52 |  |
| 5 | -19.9 | 0.2 | air |  |
| 6 | 15.451 | 4.27 | 1.4339/95.57 |  |
| 7 | -16.087 | 7.25 | 1.6727/32.17 |  |
| 8 | 11.863 | 4.7 | air |  |
| 9 | -7.017 | 1.65 | 1.6127/44.41 |  |
| 10 | 94.422 | 7 | 1.5932/67.87 |  |
| 11 | -12.305 | 0.2 | air |  |
| 12 | 209.577 | 4.2 | 1.7408/27.63 |  |
| 13 | -24.512 | 0.5 | air |  |
| 14 | -49.165 | 2 | 1.744/45 |  |
| 15 | 22.005 | 5 | 1.4978/82.52 |  |
| 16 | -50.715 | 100 | air |  |
| 17 | 75.043 | 5.1 | 1.6228/57.03 | imaging lens |
| 18 | -75.043 | 2 | 1.7495/35.19 |  |
| 19 | 1600.58 | 7.5 | air |  |
| 20 | 50.256 | 5.1 | 1.6676/41.96 |  |
| 21 | -84.541 | 1.8 | 1.6127/44.41 |  |
| 22 | 36.911 | 10 | air |  |
| 23 | infinity | 30 | 1.5688/56.04 | prism |
| 24 | infinity | 139.31 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -10 |  | 0.06 | printed | text.md: focal lengths 200 and 20 |
| fo | focal length of the objective (surfaces 2 to 16) |  | 20 | mm | 0.08 | printed | text.md: F |
| ft | focal length of the imaging lens (surfaces 17 to 24) |  | 200 | mm | 0.8 | printed | text.md: fI |
| bft | image of parallel light behind the prism (surfaces 17 to 24) |  | 139.31 | mm | 0.05 | printed | Table 1, text.md: d25 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is on the underside of the cover glass, so its distance is the thickness of the glass.
- The ray trace gives a path difference of 0.26 wavelengths over the whole aperture of 0.45.
- The place of the phase ring is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
