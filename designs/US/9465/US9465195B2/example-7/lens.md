# Camera lens, 5 elements, 28.327 mm, f/3.51

- lens: US9465195B2/example-7
- source: US9465195B2
- example: Example 7, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.327
- f_number: 3.51
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 2 aspheric surfaces. The focal length is 28.327 mm at f/3.51.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.6773 | 0.76 | 1.761821 / 26.52 | element 1 |
| 2 | 8.7504 | 2.1 | 1.882997 / 40.76 | element 2 |
| 3 | 75.4363 | 2.49 | air |  |
| 4 | infinity | 4 | air | stop |
| 5 | -8.015 | 3.3 | 1.6779 / 54.89 | element 3, asphere |
| 6 | -7.3995 | 5.82 | air | asphere |
| 7 | -6.75 | 0.85 | 1.805181 / 25.42 | element 4 |
| 8 | -12.7879 | 1.06 | air |  |
| 9 | 44.0757 | 3.7 | 1.882997 / 40.76 | element 5 |
| 10 | -81.5114 | 2.49 | air |  |
| 11 | infinity | 2.8 | 1.55 / 55 |  |
| 12 | infinity | 5.451805 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -2.92965201E-04 | 1.38468205E-04 | -5.89198633E-04 | 5.74438926E-04 | -3.37660245E-04 | 1.02593835E-04 | -1.50290921E-05 |
| 6 | 0 | -4.51775607E-04 | 9.09632033E-04 | -9.22465329E-04 | 3.83474684E-04 | -6.66733865E-05 | -2.94453845E-06 | 2.44745612E-06 |

| surface | A10 |
|---|---|
| 5 | 7.25609481E-07 |
| 6 | -2.35201079E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.327 | mm | 0.113 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
