# Zoom lens, 6 elements, 6.15 to 23.5 mm, f/3.98 to 7.13

- lens: US5999329A/table-4
- source: US5999329A
- example: Fourth Embodiment (Table 4) in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.15 to 23.5
- f_number: 3.98 to 7.13
- half_field_deg: 26.24 to 7.125
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 6
elements and 2 aspheric surfaces. The focal length is 6.15 to 23.5 mm at f/3.98 to 7.13, with a half
field of 26.24 to 7.125 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.15 | 3.98 | 26.24 | 11.3727 | 0.3 | 1.9329 | 1 |
| 2 | 12 | 5.8 | 13.775 | 6.0114 | 0.4643 | 7.1298 | 1 |
| 3 | 23.5 | 7.13 | 7.125 | 1.35 | 1.328 | 10.9277 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.8343 | 0.8 | 1.59142 / 64.2 | element 1 |
| 2 | 5.0332 | d2 | air | asphere |
| 3 | 8.5815 | 1.1 | 1.76078 / 47.73 | element 2 |
| 4 | -20.4841 | 0.1 | air |  |
| 5 | 3.3532 | 1.3 | 1.48914 / 70.45 | element 3 |
| 6 | 13.0565 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -24.8985 | 0.8 | 1.85504 / 23.83 | element 4 |
| 9 | 2.3282 | 1.316 | air |  |
| 10 | 5.139 | 1.229 | 1.51872 / 64.2 | element 5 |
| 11 | -42.5979 | d11 | air |  |
| 12 | -9.7004 | 2.2 | 1.75457 / 35.04 | element 6, asphere |
| 13 | -4.4607 | 0.5 | air |  |
| 14 | infinity | 3.05 | 1.51872 / 64.2 | protection glass |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.34607E-04 | 2.12045E-05 | -8.14995E-06 | 4.61674E-07 |
| 12 | 0 | -1.48844E-03 | -3.62969E-04 | 2.75344E-05 | -1.4769E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.15 | mm | 0.0246 | printed | Fourth Embodiment (Table 4) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.012 | printed | Fourth Embodiment (Table 4) in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Fourth Embodiment (Table 4) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.012 | printed | Fourth Embodiment (Table 4) in text.md |
| f_3 | focal length | position 3 | 23.5 | mm | 0.094 | printed | Fourth Embodiment (Table 4) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.012 | printed | Fourth Embodiment (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The changing space behind the second lens group is D6 in the lens table and D7 in the table of
  spaces. It is the space in front of the stop.
- Two powers of ten are damaged in the text: C4 of surface 2 is printed as "-2.34607 x 10", C4 of
  surface 12 as "-1.48844 = 10^-7". They are taken as 10^-4 and 10^-3: of all combinations only this
  one makes the picture sharp over the whole field at all three positions (within 0.03 mm), with the
  printed image height of 3.00 mm at the edge.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0025 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
