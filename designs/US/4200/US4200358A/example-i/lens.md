# Television zoom lens with two beam splitters, I, f/1.4

- lens: US4200358A/example-i
- source: US4200358A
- example: EXAMPLE I in text.md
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
| 1 | 1 | 1.4 | 28 | 0.1438 | 6.0267 | 0.3992 | 1.390851 |
| 2 | 4.1863 | 1.4 | not given | 4.3472 | 1.4222 | 0.8004 | 1.390843 |
| 3 | 9.5964 | 1.4 | 3 | 5.5996 | 0.6429 | 0.3273 | 1.390844 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.9639 | 0.5084 | 1.80518 / 25.4 | element 1 |
| 2 | 16.6244 | 1.4983 | 1.60311 / 60.7 | element 2 |
| 3 | -18.5615 | 0.0224 | air |  |
| 4 | 14.8846 | 0.8427 | 1.60311 / 60.7 | element 3 |
| 5 | infinity | 0.0224 | air |  |
| 6 | 6.4009 | 0.9515 | 1.60311 / 60.7 | element 4 |
| 7 | 13.6142 | d7 | air |  |
| 8 | 8.425 | 0.1944 | 1.713 / 53.9 | element 5 |
| 9 | 2.1745 | 0.8646 | air |  |
| 10 | -3.2902 | 0.1944 | 1.713 / 53.9 | element 6 |
| 11 | 2.4903 | 0.6742 | 1.80518 / 25.4 | element 7 |
| 12 | 27.2391 | d12 | air |  |
| 13 | -3.2651 | 0.1495 | 1.762 / 40.2 | element 8 |
| 14 | 4.2084 | 0.3681 | 1.80518 / 25.4 | element 9 |
| 15 | infinity | d15 | air |  |
| 16 | 25.9631 | 0.4468 | 1.60311 / 60.7 | element 10 |
| 17 | -5.2782 | 0.015 | air |  |
| 18 | 8.6093 | 0.461 | 1.60311 / 60.7 | element 11 |
| 19 | -13.978 | 0.1047 | air |  |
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
| f_1 | focal length | position 1 | 1 | mm | 0.002 | printed | EXAMPLE I in text.md |
| f_2 | focal length | position 2 | 4.1863 | mm | 0.002 | printed | EXAMPLE I in text.md |
| f_3 | focal length | position 3 | 9.5964 | mm | 0.002 | printed | EXAMPLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 29 is printed as 0.2243. Used here: 0.0224, as at the same place in
  example II. With it the focal lengths fit within 0.1 % and the light comes together; with 0.2243
  it does not.
- All lengths are for a shortest focal length of 1.
- The text places the diaphragm between surfaces 15 and 16, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
