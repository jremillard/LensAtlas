# Wide-angle lens, 9 elements, 100 mm, f/4

- lens: US4173395A/example-4
- source: US4173395A
- example: Example 4 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle retrofocus lens
system". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/4, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.68 behind surface 10, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 232.77 | 4.74 | 1.6228 / 57 | element 1 |
| 2 | 79.985 | 10.73 | air |  |
| 3 | 240.46 | 10.39 | 1.62041 / 60.3 | element 2 |
| 4 | -452.66 | 6.98 | air |  |
| 5 | 47.913 | 4.29 | 1.67003 / 47.3 | element 3 |
| 6 | 32.783 | 13.68 | air |  |
| 7 | -265.06 | 42.07 | 1.60881 / 58.9 | element 4 |
| 8 | -156.27 | 0.18 | air |  |
| 9 | 78.02 | 4.85 | 1.80518 / 25.4 | element 5 |
| 10 | 229.25 | 5.97 | air |  |
| 11 | 961.07 | 25 | 1.80518 / 25.4 | element 6 |
| 12 | 78.88 | 4.4 | air |  |
| 13 | -148.96 | 5.37 | 1.816 / 46.6 | element 7 |
| 14 | -52.33 | 0.18 | air |  |
| 15 | -103.47 | 4.47 | 1.64769 / 33.8 | element 8 |
| 16 | 64.743 | 11.09 | 1.755 / 52.3 | element 9 |
| 17 | -110.345 | 129.59 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 129.59 | mm | 0.07 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: calculated from the printed place of the entrance pupil, 0.591 focal lengths behind surface
  1.
- The patent does not say where the diaphragm is. The entrance pupil is 0.591 focal lengths behind
  surface 1 (EP in the table of coefficients).
- The table was read by an AI from the text of the patent and traced before it was taken.
