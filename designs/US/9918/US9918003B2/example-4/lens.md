# Miniature camera lens, 6 elements, 5.2 mm, f/2.88

- lens: US9918003B2/example-4
- source: US9918003B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup
apparatus, image pickup system, lens apparatus, control method, and non-transitory computer-readable
storage medium". It has 6 elements and 12 aspheric surfaces. The focal length is 5.2 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.963 | 1.3 | 1.62041 / 60.3 | element 1, asphere |
| 2 | 2.063 | 3.16 | air | asphere |
| 3 | 5.403 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -11.15 | 0.6 | air | asphere |
| 5 | -43.751 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | 15.608 | 0.1 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.764 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | -66.999 | 2.94 | air | asphere |
| 10 | 14.404 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | -9.5 | 0.5 | air | asphere |
| 12 | -17.138 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 11.853 | 2.872587 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -24.7869 | -2.02166E-03 | 5.43003E-05 |
| 2 | -1.79551 | 1.25374E-02 | -4.89811E-05 |
| 3 | 2.24981 | 2.67772E-03 | 1.71832E-04 |
| 4 | -21.5785 | 1.38585E-03 | -4.29296E-05 |
| 5 | -7.77189 | 2.90232E-03 | -1.23226E-03 |
| 6 | 55.2064 | 2.30902E-03 | -9.38603E-04 |
| 8 | 0.643691 | 1.22013E-03 | 3.62473E-04 |
| 9 | -69.5418 | 3.79577E-03 | 8.00925E-04 |
| 10 | -90 | 5.32715E-03 | 4.1494E-04 |
| 11 | 13.6769 | -2.97992E-03 | 1.4385E-03 |
| 12 | -90 | -2.16468E-02 | 4.36176E-04 |
| 13 | 14.056 | -1.25552E-02 | 5.78256E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.87 | mm | 0.0115 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
