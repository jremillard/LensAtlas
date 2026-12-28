# Wide-angle lens, 6 elements, 3.408 mm, f/1.6

- lens: US9753259B2/embodiment-3
- source: US9753259B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.408
- f_number: 1.6
- half_field_deg: 90.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 6 elements and 6 aspheric surfaces. The focal length is 3.408 mm at f/1.6,
with a half field of 90.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.77321 | 2.232047 | 1.497 / 81.61 | element 1 |
| 2 | 5.26359 | 2.477945 | air |  |
| 3 | 18.41423 | 0.853001 | 1.51633 / 64.1 | element 2 |
| 4 | 5.2492 | 1.837199 | air |  |
| 5 | -104.47 | 8.795838 | 1.65 / 21.4 | element 3, asphere |
| 6 | 66.72218 | 0.058462 | air | asphere |
| 7 | infinity | 0.052067 | air | stop |
| 8 | 9.30752 | 2.404947 | 1.497 / 81.61 | element 4 |
| 9 | -8.17008 | 1.512149 | air |  |
| 10 | 5.82652 | 3.07992 | 1.565 / 58 | element 5, asphere |
| 11 | -18.1274 | 0.554318 | air | asphere |
| 12 | -11.2323 | 0.622305 | 1.65 / 21.4 | element 6, asphere |
| 13 | 192.2671 | 1 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 3.662281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -8.95217 | -1.06346E-03 | -5.48917E-05 | 1.16564E-06 | -1.24968E-07 |
| 6 | -28.897867 | -2.63319E-04 | 2.70072E-05 | 9.2164E-08 | 9.00631E-09 |
| 10 | -4.590841 | 1.83242E-03 | -1.01493E-04 | 1.29923E-08 | -3.13883E-08 |
| 11 | 2.805394 | -2.81557E-03 | 9.02524E-05 | 1.79522E-06 | -1.05969E-07 |
| 12 | -5.647697 | -1.07933E-03 | 5.02717E-05 | 9.97081E-06 | -3.60233E-07 |
| 13 | 19.519685 | 3.1328E-03 | -4.58211E-05 | 2.44375E-06 | -1.68579E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.40816 | mm | 0.0136 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.6113 | mm | 0.0929 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.5 | mm | 0.116 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -60.8831 | mm | 0.487 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.15347 | mm | 0.0732 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.15903 | mm | 0.0653 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.1715 | mm | 0.129 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated -61.3991), `f_element6` (calculated -16.307): element
  of n=1.65 or 2.00 gives a focal length about 0.6-2% longer than printed, consistently; the printed
  value fits an index at 555 nm, not the listed one.
