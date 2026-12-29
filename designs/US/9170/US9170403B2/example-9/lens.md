# Miniature camera lens, 5 elements, 3.19 mm

- lens: US9170403B2/example-9
- source: US9170403B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.02
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.19 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.47289 | 0.387 | 1.53391 / 55.89 | element 1, asphere |
| 2 | 2.66051 | 0.06 | air | asphere |
| 3 | infinity | 0.189 | air | stop |
| 4 | 6.35692 | 0.339 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.91879 | 0.121 | air | asphere |
| 6 | 3.63074 | 0.54 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -7.89233 | 0.262 | air | asphere |
| 8 | 2.06359 | 0.304 | 1.54488 / 54.87 | element 4, asphere |
| 9 | 4.66118 | 0.568 | air | asphere |
| 10 | 2.94594 | 0.458 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.08638 | 0.581 | air | asphere |
| 12 | infinity | 0.092 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.88802 | 2.87287E-02 | -1.44789E-01 | -3.7821E-01 | 2.86069E+00 | -7.02226E+00 | 7.83791E+00 | -3.71202E+00 |
| 2 | 6.59595 | 2.81425E-03 | -1.05765E-01 | -1.81132E-01 | 3.42041E-01 | -4.81392E-01 | 2.9423E-01 | -2.21937E-01 |
| 4 | 4 | 6.4782E-02 | -1.06524E+00 | 4.69633E+00 | -1.4986E+01 | 2.77662E+01 | -2.92119E+01 | 1.54888E+01 |
| 5 | -18.8043 | 1.37174E-01 | -1.3279E+00 | 5.02802E+00 | -1.23109E+01 | 1.87154E+01 | -1.74889E+01 | 9.39371E+00 |
| 6 | -8.93125 | -3.90978E-02 | 1.66571E-01 | -1.4509E+00 | 4.82216E+00 | -8.46906E+00 | 8.09308E+00 | -3.86008E+00 |
| 7 | 40.8777 | -1.20746E-01 | 6.04293E-01 | -3.4691E+00 | 8.39432E+00 | -1.14784E+01 | 9.19811E+00 | -4.04141E+00 |
| 8 | 0.51484 | 2.87768E-02 | -4.34143E-01 | 6.3113E-01 | -1.01571E+00 | 1.24149E+00 | -1.26718E+00 | 7.41117E-01 |
| 9 | -8.18541 | -6.21545E-03 | -1.76532E-02 | -1.50386E-01 | 9.19259E-01 | -1.91408E+00 | 1.7133E+00 | -6.92618E-01 |
| 10 | -4.95064 | 6.90835E-02 | -7.8085E-01 | 5.58526E-01 | -3.97998E-03 | -1.35326E-01 | 8.46161E-02 | -3.11372E-02 |
| 11 | -5.28187 | 1.07934E-01 | -5.27088E-01 | 5.1397E-01 | -1.93343E-01 | -8.5345E-03 | 3.13255E-02 | -9.7916E-03 |

| surface | A10 |
|---|---|
| 1 | 2.89385E-01 |
| 2 | -3.31229E-02 |
| 4 | -2.92267E+00 |
| 5 | -2.19979E+00 |
| 6 | 6.94611E-01 |
| 7 | 7.70494E-01 |
| 8 | -1.72176E-01 |
| 9 | 1.04021E-01 |
| 10 | 4.99242E-03 |
| 11 | 1.03286E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.76 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
