# Miniature camera lens, 7 elements, 4.5279 mm, f/1.8953

- lens: US11531188B2/table-5
- source: US11531188B2
- example: TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5279
- f_number: 1.8953
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TAMRON CO., LTD. from the patent "Imaging optics and imaging device
including seven lenses of -++-++- or -++-+-refractive powers". It has 7 elements and 12 aspheric
surfaces. The focal length is 4.5279 mm at f/1.8953.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.8953 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 15, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.5490 | 0.7273 | 1.53113 / 55.75 | element 1, asphere |
| 2 | 3.6218 | 0.2 | air | asphere |
| 3 | 2.3342 | 1.6013 | 1.53113 / 55.75 | element 2, asphere |
| 4 | -4.7294 | 0.0712 | air | asphere |
| 5 | 3.5208 | 1.6169 | 1.53113 / 55.75 | element 3, asphere |
| 6 | -4.4063 | 0.1 | air | asphere |
| 7 | -7.7044 | 0.4317 | 1.65096 / 21.51 | element 4, asphere |
| 8 | 4.4573 | 0.2 | air | asphere |
| 9 | 22.6884 | 0.3035 | 1.53113 / 55.75 | element 5 |
| 10 | 25.9476 | 0.2 | air |  |
| 11 | -32.3231 | 1.2855 | 1.65096 / 21.51 | element 6, asphere |
| 12 | -2.5725 | 0.1202 | air | asphere |
| 13 | 4.1734 | 0.5175 | 1.65096 / 21.51 | element 7, asphere |
| 14 | 1.5065 | 1.685734 | air | asphere |
| 15 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.266071 | 3.48007E-02 | -8.3869E-03 | 1.50845E-03 | -1.53475E-04 | 6.41741E-06 | 0 |
| 2 | -1.01817 | -5.34179E-03 | 1.85838E-02 | -9.39753E-03 | 2.44157E-03 | -2.17583E-04 | 0 |
| 3 | -2.64697 | -2.82684E-02 | 1.74984E-02 | -7.66512E-03 | 1.65418E-03 | -1.23781E-04 | 0 |
| 4 | -11.9299 | -1.74543E-03 | -6.50626E-03 | 1.9558E-03 | -2.963E-04 | 1.71864E-05 | 0 |
| 5 | 0.170443 | 2.711E-02 | -1.01686E-02 | 3.28378E-03 | 8.45885E-04 | -6.80036E-04 | 1.22376E-04 |
| 6 | 0.249301 | 4.13725E-02 | -7.35554E-02 | 7.64984E-02 | -4.28154E-02 | 1.23029E-02 | -1.4459E-03 |
| 7 | 20.4746 | 2.20051E-02 | -8.1893E-02 | 9.48505E-02 | -5.48791E-02 | 1.55955E-02 | -1.82366E-03 |
| 8 | -7.14756 | 9.38008E-03 | -2.96526E-02 | 3.73411E-02 | -2.11181E-02 | 6.23318E-03 | -7.59993E-04 |
| 11 | 283.457 | 1.69911E-02 | -2.66225E-02 | 1.45464E-02 | -6.72806E-03 | 1.82078E-03 | -2.00646E-04 |
| 12 | -10 | 5.43304E-03 | -2.86994E-02 | 1.7862E-02 | -6.17396E-03 | 1.14628E-03 | -8.60263E-05 |
| 13 | -0.310456 | -9.94554E-02 | 1.43312E-02 | 4.13219E-04 | -2.65807E-04 | 2.86489E-05 | -1.6697E-06 |
| 14 | -6.26085 | -4.28858E-02 | 8.69099E-03 | -9.3967E-04 | 4.80754E-05 | 3.01068E-07 | -1.02613E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5279 | mm | 0.0222 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.8531 for the last distance. There the rays do not meet: they come together
  1.6857 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 2, 3, 4, 5, 7, 8,
  9, 10, 11, 12, 13, 14, 15, 16.
