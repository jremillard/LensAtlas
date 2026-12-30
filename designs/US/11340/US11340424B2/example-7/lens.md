# Miniature camera lens, 8 elements, f/1.596

- lens: US11340424B2/example-7
- source: US11340424B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.309
- f_number: 1.596
- half_field_deg: 40.155
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 8 elements and 12 aspheric surfaces. The focal length is 4.309 mm at f/1.596, with a
half field of 40.155 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.871 | 0.778 | 1.546 / 56.11 | element 1 |
| 2 | 9.08 | 0.142 | air | asphere |
| 3 | 14.426 | 0.23 | 1.677 / 19.24 | element 2, stop |
| 4 | 4.308 | 0.246 | air | asphere |
| 5 | 5.887 | 0.396 | 1.546 / 56.11 | element 3, asphere |
| 6 | 11.468 | 0.197 | air | asphere |
| 7 | 7.406 | 0.256 | 1.677 / 19.27 | element 4, asphere |
| 8 | 6.67 | 0.318 | air |  |
| 9 | -6.091 | 0.567 | 1.546 / 56.11 | element 5, asphere |
| 10 | -1.673 | 0.025 | air | asphere |
| 11 | -29.144 | 0.3 | 1.546 / 56.11 | element 6, asphere |
| 12 | -8.272 | 0.025 | air | asphere |
| 13 | -7.714 | 0.35 | 1.546 / 56.11 | element 7, asphere |
| 14 | -7.228 | 0.264 | air | asphere |
| 15 | -6.33 | 0.3 | 1.546 / 56.11 | element 8, asphere |
| 16 | 1.858 | 0.153 | air |  |
| 17 | infinity | 0.21 | 1.518 / 64.17 |  |
| 18 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.0633 | 4.33E-02 | -1.029E-01 | 2.763E-01 | -4.432E-01 | 4.446E-01 | -2.8E-01 | 1.065E-01 | -2.24E-02 | 2E-03 |
| 2 | 5.7198 | -4.46E-02 | 8.92E-02 | -2.735E-01 | 5.366E-01 | -6.849E-01 | 5.629E-01 | -2.886E-01 | 8.4E-02 | -1.06E-02 |
| 3 | -4.7433 | -9.54E-02 | 3.142E-01 | -1.2053E+00 | 3.1368E+00 | -5.0428E+00 | 5.0474E+00 | -3.0623E+00 | 1.0313E+00 | -1.479E-01 |
| 4 | -6.8939 | -4.89E-02 | 7.07E-02 | 4.2E-02 | -6.661E-01 | 2.0606E+00 | -3.2101E+00 | 2.7869E+00 | -1.2842E+00 | 2.464E-01 |
| 5 | -9.545 | -8.4E-02 | 4.445E-01 | -2.3444E+00 | 6.5487E+00 | -1.12592E+01 | 1.2027E+01 | -7.761E+00 | 2.7681E+00 | -4.176E-01 |
| 6 | -8.1202 | -6.09E-02 | -3.04E-02 | 1.542E-01 | -5.663E-01 | 9.636E-01 | -9.982E-01 | 6.448E-01 | -2.32E-01 | 3.44E-02 |
| 7 | 8.393 | -2.82E-01 | 6.104E-01 | -2.0586E+00 | 4.442E+00 | -6.1262E+00 | 5.3184E+00 | -2.7949E+00 | 8.116E-01 | -1.003E-01 |
| 8 | -16.9723 | -2.08E-01 | 3.147E-01 | -8.767E-01 | 1.6222E+00 | -1.9279E+00 | 1.4724E+00 | -6.933E-01 | 1.816E-01 | -2E-02 |
| 9 | -27.606 | -7.07E-02 | 2.362E-01 | -5.507E-01 | 6.652E-01 | -4.825E-01 | 2.246E-01 | -6.76E-02 | 1.2E-02 | -1E-03 |
| 10 | -1.2807 | 1.478E-01 | -2.466E-01 | 2.136E-01 | -1.292E-01 | 6.22E-02 | -2.09E-02 | 4.2E-03 | -5E-04 | 0 |
| 11 | -3.6588 | 1.163E-01 | -2.758E-01 | 2.744E-01 | -1.767E-01 | 7.06E-02 | -1.71E-02 | 2.4E-03 | -2E-04 | 0 |
| 12 | 1.5936 | -2.08E-02 | 4.36E-02 | -3.55E-02 | 1.34E-02 | -2.8E-03 | 3E-04 | 0 | 0 | 0 |
| 13 | -4.2761 | 9.42E-02 | -1.361E-01 | 7.94E-02 | -2.54E-02 | 4.9E-03 | -6E-04 | 0 | 0 | 0 |
| 14 | -43.4471 | 2.139E-01 | -3.417E-01 | 2.495E-01 | -1.017E-01 | 2.48E-02 | -3.7E-03 | 3E-04 | 0 | 0 |
| 15 | -99 | -1.257E-01 | -3.64E-02 | 1.176E-01 | -6.88E-02 | 2E-02 | -3.3E-03 | 3E-04 | 0 | 0 |
| 16 | -1.3165 | -2.595E-01 | 1.617E-01 | -6.44E-02 | 1.68E-02 | -2.9E-03 | 3E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.64 | mm | 0.086 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 4.309 | mm | 0.0172 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 4.309 mm follows from the table.
