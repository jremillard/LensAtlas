# Camera lens, 10 elements, 100 mm, f/4

- lens: US4311367A/embodiment-6
- source: US4311367A
- example: Embodiment 6 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 10
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.945 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187 | 19.58 | 1.50032 / 81.9 | element 1 |
| 2 | 490.62 | 0.35 | air |  |
| 3 | 130.86 | 3.5 | 1.50032 / 81.9 | element 2 |
| 4 | 59.09 | 20.63 | air |  |
| 5 | 143.36 | 3.85 | 1.60729 / 59.5 | element 3 |
| 6 | 50.35 | 20.98 | air |  |
| 7 | 1398.6 | 13.99 | 1.77279 / 49.4 | element 4 |
| 8 | 67.13 | 34.97 | 1.62004 / 36.3 | element 5 |
| 9 | -274.91 | 0.35 | air |  |
| 10 | 103.15 | 37.76 | 1.58913 / 61.2 | element 6 |
| 11 | -101.05 | 11.89 | air |  |
| 12 | -70.28 | 14.69 | 1.75692 / 31.7 | element 7 |
| 13 | 178.32 | 1.71 | air |  |
| 14 | -335.66 | 8.39 | 1.62299 / 58.1 | element 8 |
| 15 | -69.23 | 6.99 | air |  |
| 16 | -839.16 | 10.49 | 1.6228 / 56.9 | element 9 |
| 17 | -69.93 | 0.35 | air |  |
| 18 | -73.43 | 3.5 | 1.62588 / 35.6 | element 10 |
| 19 | -86.73 | 167.24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 6 in text.md |
| bf | paraxial focus from the last surface |  | 167.24 | mm | 0.6 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The description leaves out r10. Claim 10 prints 103.15, and the focal length and back focal length
  follow.
- Focusing: at the printed magnification of 1/40 the space d15 becomes 4.44. Then the image stays in
  its place at a calculated magnification of 1/40.2.
- Focusing: at the printed magnification of 1/40 the space d15 becomes 5.28 and d17 2.06. Then the
  image stays in its place at a calculated magnification of 1/40.3.
- Stop: the text says that it is behind the positive lens and in front of the hollow lens of the
  rear group. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
