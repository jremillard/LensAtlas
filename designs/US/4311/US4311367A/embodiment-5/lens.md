# Camera lens, 8 elements, 100 mm, f/2

- lens: US4311367A/embodiment-5
- source: US4311367A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Wide angle photographic lens". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 16.62 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.27 | 8.38 | 1.51835 / 60.3 | element 1 |
| 2 | 54.19 | 51.57 | air |  |
| 3 | 97.91 | 30.63 | 1.78797 / 47.5 | element 2 |
| 4 | -141.36 | 7.33 | 1.7552 / 27.5 | element 3 |
| 5 | -186.7 | 33.25 | air |  |
| 6 | -66.99 | 3.14 | 1.7847 / 26.1 | element 4 |
| 7 | 195.03 | 3.9 | air |  |
| 8 | -195.55 | 2.09 | 1.7847 / 26.1 | element 5 |
| 9 | infinity | 7.85 | 1.80218 / 44.7 | element 6 |
| 10 | -69.37 | 9.686 | air |  |
| 11 | -3259.16 | 7.07 | 1.84042 / 43.3 | element 7 |
| 12 | -156.55 | 0.26 | air |  |
| 13 | 1492.15 | 5.76 | 1.84042 / 43.3 | element 8 |
| 14 | -406.85 | 101.05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |
| bf | paraxial focus from the last surface |  | 101.05 | mm | 0.6 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focusing: at the printed magnification of 1/40 the space d10 becomes 4.686 and d12 5.26. Then the
  image stays in its place at a calculated magnification of 1/40.0.
- The patent numbers the cemented faces 3' and 7'. So its d8 and d10 are d10 and d12 here.
- Stop: the text says that it is behind the positive lens and in front of the hollow lens of the
  rear group. The middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
