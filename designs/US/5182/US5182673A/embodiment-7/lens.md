# Zoom lens, 8 elements, 36.499 to 101.996 mm, f/2.9 to 5.9

- lens: US5182673A/embodiment-7
- source: US5182673A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.499 to 101.996
- f_number: 2.9 to 5.9
- half_field_deg: 31.75 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 8 elements and 2 aspheric surfaces. The focal length is 36.499 to 101.996 mm at f/2.9 to 5.9,
with a half field of 31.75 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d17 |
|---|---|---|---|---|---|
| 1 | 36.499 | 2.9 | 31.75 | 29.385 | 6.904791 |
| 2 | 60.998 | not given | not given | 11.372 | 16.73927 |
| 3 | 101.996 | 5.9 | 11.8 | 0.585 | 33.19817 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.138 | 0.887 | 1.834 / 37.34 | element 1 |
| 2 | 28.026 | 0.853 | air |  |
| 3 | 29.944 | 4.583 | 1.84666 / 23.83 | element 2 |
| 4 | 169.05 | d4 | air |  |
| 5 | 18.918 | 6.622 | 1.48749 / 70.44 | element 3 |
| 6 | -87.255 | 2.089 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 25.961 | 3.318 | 1.54814 / 45.82 | element 4, asphere |
| 9 | -49.591 | 0.138 | air |  |
| 10 | -41.883 | 0.8 | 1.84666 / 23.83 | element 5 |
| 11 | 59.536 | 5.669 | air |  |
| 12 | infinity | 10.795 | air |  |
| 13 | 137.981 | 7.042 | 1.68893 / 31.16 | element 6 |
| 14 | -13.085 | 2.279 | 1.883 / 40.8 | element 7 |
| 15 | -84.9 | 7.786 | air |  |
| 16 | -12.568 | 0.8 | 1.497 / 81.61 | element 8, asphere |
| 17 | -36.562 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.182221 | -7.870754E-06 | -7.371219E-08 | 8.003773E-11 | -4.319129E-12 |
| 16 | -0.73049 | -1.862161E-05 | 8.06408E-08 | -1.216524E-09 | 3.255338E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.499 | mm | 0.146 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 60.998 | mm | 0.244 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 101.996 | mm | 0.408 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 44 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- Surface 12 is the second diaphragm (a plane without power). The patent says that its opening stays
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
