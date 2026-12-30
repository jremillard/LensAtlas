# Zoom lens, 16 elements, 29.01 to 105.43 mm, f/4 to 7.65

- lens: US5331463A/embodiment-4
- source: US5331463A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 105.43
- f_number: 4 to 7.65
- half_field_deg: 36.71 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 16
elements and 1 aspheric surface. The focal length is 29.01 to 105.43 mm at f/4 to 7.65, with a half
field of 36.71 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d26 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 29.01 | 4 | 36.71 | 1.75 | 1.5 | 17.439 | 9.28337 |
| 2 | 54.44 | not given | not given | 1.75 | 15.621 | 8.661 | 32.67694 |
| 3 | 105.43 | 7.65 | 11.6 | 1.75 | 21.576 | 2.636 | 81.81546 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.2807 | 1.2 | 1.6968 / 55.52 | element 1 |
| 2 | 28.1453 | 7.056 | air |  |
| 3 | 31.7325 | 5.4876 | 1.53172 / 48.9 | element 2 |
| 4 | 302.3165 | d4 | air |  |
| 5 | -125.1445 | 1 | 1.834 / 37.16 | element 3 |
| 6 | 33.3387 | 0.6923 | air |  |
| 7 | 40.674 | 3.6156 | 1.65844 / 50.86 | element 4 |
| 8 | -1157.9848 | 0.15 | air |  |
| 9 | 32.3632 | 5.6348 | 1.51823 / 58.96 | element 5 |
| 10 | -60.9035 | d10 | air |  |
| 11 | -87.8043 | 1 | 1.7859 / 44.18 | element 6 |
| 12 | 16.2024 | 0.9097 | air |  |
| 13 | 31.3832 | 2.9131 | 1.7847 / 26.22 | element 7 |
| 14 | -49.7711 | 3.5341 | air |  |
| 15 | -18.0019 | 1.2081 | 1.6583 / 53.44 | element 8 |
| 16 | -22.3951 | 4.7231 | air |  |
| 17 | infinity | 3.4676 | air | stop |
| 18 | -115 | 2.13 | 1.68893 / 31.08 | element 9 |
| 19 | -64.56 | 0.5 | air |  |
| 20 | 484.4333 | 3.3939 | 1.54739 / 53.55 | element 10 |
| 21 | -26.1713 | 0.5903 | air |  |
| 22 | 146.1389 | 0.435 | 1.78472 / 25.71 | element 11 |
| 23 | 17.3114 | 5.4869 | 1.58313 / 59.36 | element 12 |
| 24 | -25.9767 | 1.25 | air |  |
| 25 | -19.9068 | 1.483 | 1.741 / 52.68 | element 13 |
| 26 | -20.9013 | d26 | air |  |
| 27 | -38.0869 | 2.7902 | 1.84666 / 23.78 | element 14 |
| 28 | -21.4684 | 2.6534 | air |  |
| 29 | -16.2903 | 0.3593 | 1.52492 / 51.77 | element 15, asphere |
| 30 | -17.4211 | 1.35 | 1.7725 / 49.66 | element 16 |
| 31 | 82.1742 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 29 | 0 | 2.0587E-05 | 8.6201E-08 | -4.8242E-10 | 2.7293E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 54.44 | mm | 0.218 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 105.43 | mm | 0.422 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0059 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
