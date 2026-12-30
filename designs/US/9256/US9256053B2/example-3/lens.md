# Miniature camera lens, 5 elements, 4.212 mm

- lens: US9256053B2/example-3
- source: US9256053B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.212
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.212
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.21939 | 0.634 | 1.5434 / 56.04 | element 1, asphere |
| 2 | -16.01034 | 0.024 | air | asphere |
| 3 | -22.66325 | 0.2 | 1.63551 / 23.9 | element 2, asphere |
| 4 | 3.35058 | 0.056 | air | asphere |
| 5 | infinity | 0.325 | air | stop |
| 6 | -2.72872 | 0.605 | 1.63551 / 23.9 | element 3, asphere |
| 7 | -3.12683 | 0.472 | air | asphere |
| 8 | -1.45769 | 0.337 | 1.5434 / 56.04 | element 4, asphere |
| 9 | -1.29326 | 0.735 | air | asphere |
| 10 | -11.48373 | 0.202 | 1.5434 / 56.04 | element 5, asphere |
| 11 | 2.2464 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.016 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.7479079 | 3.2599645E-01 | -2.0314144E-01 | 1.6827661E-01 | 3.9390055E-03 | -3.9073175E-02 | -1.3573368E-02 |
| 2 | -11 | 1.0565895E-01 | -1.2898101E-01 | 1.962607E-01 | -2.0021348E-01 | 5.0960716E-02 | 7.2142391E-02 |
| 3 | 9 | 8.0739503E-02 | 5.6175812E-03 | 1.6603389E-01 | -6.7511992E-01 | 1.1101817E+00 | -4.6426637E-01 |
| 4 | 8.9369397 | 2.0029302E-02 | 9.638121E-02 | 3.1738336E-02 | -2.2912745E-02 | 4.8862029E-01 | 3.9064466E-02 |
| 6 | -8.1849228 | -6.874559E-02 | -3.4130743E-01 | 9.1904077E-01 | -9.9744367E-01 | 2.3107514E-01 | 0 |
| 7 | 6.6732186 | 5.6707326E-02 | -6.7285955E-02 | 1.4430643E-01 | -4.2607641E-02 | 1.0424032E-02 | 0 |
| 8 | -3.779729 | 4.0581377E-02 | -5.3370313E-02 | -1.7758507E-01 | 2.0410163E-01 | -1.0597335E-01 | 1.7025259E-02 |
| 9 | -5.0141873 | 1.7417825E-02 | 1.8553339E-02 | -7.9231391E-02 | 4.3813715E-02 | -1.0977041E-02 | 4.4280873E-04 |
| 10 | -11 | -1.024301E-03 | -3.7814154E-02 | 3.2220461E-02 | -1.1739444E-02 | 1.9022359E-03 | -1.1268871E-04 |
| 11 | -11.000009 | -7.3971505E-02 | 3.6781902E-02 | -1.5369751E-02 | 4.2119536E-03 | -6.730963E-04 | 4.2571818E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.212 | mm | 0.0168 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
