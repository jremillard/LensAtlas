# Television zoom lens with two beam splitters, III, f/1.4

- lens: US4200358A/example-iii
- source: US4200358A
- example: EXAMPLE III in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5964
- f_number: 1.4
- half_field_deg: 28 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens". It has 17
elements with spherical surfaces only. The focal length is 1 to 9.5964 mm at f/1.4, with a half
field of 28 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 28 | 0.1438 | 6.0267 | 0.3992 | 1.398857 |
| 2 | 4.1863 | 1.4 | not given | 4.3472 | 1.4222 | 0.8004 | 1.39815 |
| 3 | 9.5964 | 1.4 | 3 | 5.5996 | 0.6429 | 0.3273 | 1.391175 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70.5253 | 0.5234 | 1.80518 / 25.4 | element 1 |
| 2 | 16.594 | 1.4177 | 1.60311 / 60.7 | element 2 |
| 3 | -18.9263 | 0.0224 | air |  |
| 4 | 14.4711 | 0.8569 | 1.60311 / 60.7 | element 3 |
| 5 | -538.3921 | 0.0224 | air |  |
| 6 | 6.4879 | 0.9277 | 1.60311 / 60.7 | element 4 |
| 7 | 13.4032 | d7 | air |  |
| 8 | 8.6984 | 0.1869 | 1.713 / 53.9 | element 5 |
| 9 | 2.1072 | 0.8832 | air |  |
| 10 | -2.9966 | 0.1869 | 1.60311 / 60.7 | element 6 |
| 11 | 2.6637 | 0.6554 | 1.80518 / 25.4 | element 7 |
| 12 | 12.1432 | d12 | air |  |
| 13 | -3.2554 | 0.1346 | 1.762 / 40.2 | element 8 |
| 14 | 3.9659 | 0.3627 | 1.80518 / 25.4 | element 9 |
| 15 | -11706.58 | d15 | air |  |
| 16 | 26.4307 | 0.451 | 1.60311 / 60.7 | element 10 |
| 17 | -5.2251 | 0.015 | air |  |
| 18 | 8.7499 | 0.4696 | 1.60311 / 60.7 | element 11 |
| 19 | -13.8382 | 0.1047 | air |  |
| 20 | infinity | 1.6449 | 1.51633 / 64.1 | beam splitter |
| 21 | infinity | 0.8972 | air |  |
| 22 | 4.2149 | 0.4336 | 1.60311 / 60.7 | element 12 |
| 23 | -179.6943 | 0.0224 | air |  |
| 24 | 5.2289 | 0.4037 | 1.60311 / 60.7 | element 13 |
| 25 | -19.3257 | 0.1298 | air |  |
| 26 | -4.8322 | 0.1495 | 1.80518 / 25.4 | element 14 |
| 27 | 9.0354 | 1.7346 | air |  |
| 28 | 11.3451 | 0.4486 | 1.6485 / 53 | element 15 |
| 29 | -3.2344 | 0.0224 | air |  |
| 30 | 4.1072 | 0.4187 | 1.63636 / 35.4 | element 16 |
| 31 | -6.7594 | 0.0603 | air |  |
| 32 | -3.5498 | 0.1495 | 1.80518 / 25.4 | element 17 |
| 33 | 14.6707 | 0.1944 | air |  |
| 34 | infinity | 1.0168 | 1.63854 / 55.4 | beam splitter |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.08 | printed | EXAMPLE III in text.md |
| f_2 | focal length | position 2 | 4.1863 | mm | 0.08 | printed | EXAMPLE III in text.md |
| f_3 | focal length | position 3 | 9.5964 | mm | 0.08 | printed | EXAMPLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 29 is printed as 0.2243. Used here: 0.0224, as at the same place in
  example II. With it the focal lengths fit within 0.1 % and the light comes together; with 0.2243
  it does not.
- The radius of surface 19 is printed without its minus sign. With the minus sign the focal lengths
  fit, and example I has -13.9780 there.
- The index of the first beam splitter is printed as 1.63854 with the Abbe number 64.1. Used here:
  1.51633, as in the other two examples. Being a flat plate, it changes little.
- The patent prints for this example the same focal lengths and variable spaces as for example I.
  They may be a copy: the focal lengths are up to 0.8 % off and the image moves by 0.008.
- All lengths are for a shortest focal length of 1.
- The text places the diaphragm between surfaces 15 and 16, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
