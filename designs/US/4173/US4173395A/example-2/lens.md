# Wide-angle lens, 9 elements, 100 mm, f/3.5

- lens: US4173395A/example-2
- source: US4173395A
- example: Example 2 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle retrofocus lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 8.12 behind surface 10, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.38 | 5.36 | 1.58913 / 61.1 | element 1 |
| 2 | 74.059 | 25.37 | air |  |
| 3 | 192.96 | 10.72 | 1.62041 / 60.3 | element 2 |
| 4 | -679.98 | 0.18 | air |  |
| 5 | 53.272 | 4.82 | 1.62041 / 60.3 | element 3 |
| 6 | 34.84 | 17.87 | air |  |
| 7 | -170.094 | 38.41 | 1.49782 / 66.8 | element 4 |
| 8 | -308.92 | 0.36 | air |  |
| 9 | 138.29 | 10.72 | 1.834 / 37.2 | element 5 |
| 10 | -319.709 | 12.51 | air |  |
| 11 | -768.567 | 14.58 | 1.74077 / 27.8 | element 6 |
| 12 | 98.267 | 4.11 | air |  |
| 13 | -209.53 | 6.07 | 1.8061 / 40.9 | element 7 |
| 14 | -65.027 | 2.5 | air |  |
| 15 | -104.49 | 5.36 | 1.6727 / 32.1 | element 8 |
| 16 | 84.689 | 10.72 | 1.735 / 49.8 | element 9 |
| 17 | -84.716 | 134.59 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 134.59 | mm | 0.07 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed place of the entrance pupil, 0.735 focal lengths behind surface
  1.
- The patent does not say where the diaphragm is. The entrance pupil is 0.735 focal lengths behind
  surface 1 (EP in the table of coefficients).
- The table was read by an AI from the text of the patent and traced before it was taken.
