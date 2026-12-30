# Miniature camera lens, 5 elements, 4.325 mm, f/1.83

- lens: US8902517B2/example-1
- source: US8902517B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.325
- f_number: 1.83
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.325 mm at
f/1.83, with a half field of 27.3 degrees.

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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.926 | 0.5 | 1.5339 / 56 | element 1, asphere |
| 2 | -20.3911 | 0.1 | air | asphere |
| 3 | 2.0426 | 1.095 | 1.5311 / 55.3 | element 2, asphere |
| 4 | 22.3258 | 0.252 | air | asphere |
| 5 | infinity | 0.302 | air | stop |
| 6 | -1.7702 | 0.649 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -4.7761 | 0.316 | air | asphere |
| 8 | 1.6884 | 0.597 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 2.7641 | 0.549 | air | asphere |
| 10 | 1.4397 | 0.5 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 1.5254 | 0.5 | air | asphere |
| 12 | infinity | 0.22 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.913 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5995552 | 0 | 1.802036E-02 | 0 | -2.179541E-03 | 0 | 1.028976E-04 | 0 |
| 2 | -3.850603 | 0 | 1.932204E-02 | 0 | -2.975026E-04 | 0 | -8.039206E-04 | 0 |
| 3 | -0.2101999 | -8.028696E-03 | 8.157224E-03 | -7.974742E-03 | 1.665396E-03 | 2.264486E-03 | -9.202174E-03 | 9.780547E-05 |
| 4 | -19.69074 | -1.054013E-02 | -1.935953E-02 | -2.494181E-02 | -5.021814E-03 | 2.937579E-03 | 3.126626E-03 | 1.116364E-03 |
| 6 | -0.3541091 | 0 | -6.33043E-02 | 0 | 4.514177E-02 | 0 | -1.075283E-02 | 0 |
| 7 | 2.046584 | 0 | -1.328139E-01 | 0 | 1.454744E-01 | 0 | -1.074482E-01 | 0 |
| 8 | -0.3463647 | 0 | -1.097254E-01 | 0 | 5.091273E-02 | 0 | -1.918079E-02 | 0 |
| 9 | -0.8720309 | 0 | -2.932357E-02 | 0 | 9.205255E-03 | 0 | 4.678039E-04 | 0 |
| 10 | -2.05211 | 0 | -7.51256E-02 | 0 | 7.330544E-03 | 0 | 1.90774E-03 | 0 |
| 11 | -2.044683 | 0 | -6.655051E-02 | 0 | 5.904965E-03 | 0 | 1.149526E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -4.735551E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1.619006E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.07432E-02 | -5.945536E-04 | -7.034631E-03 | 2.199367E-05 | 2.218232E-03 | 1.103776E-04 | -4.4546E-04 |
| 4 | -6.380153E-04 | 4.477588E-04 | -2.829541E-04 | -9.772915E-04 | -8.358082E-04 | 8.374519E-04 | 0 |
| 6 | 1.519621E-02 | 0 | 4.122448E-03 | 0 | 1.431113E-03 | 0 | -9.246459E-03 |
| 7 | 6.938496E-02 | 0 | -2.585333E-02 | 0 | 6.56977E-03 | 0 | -1.332093E-03 |
| 8 | 2.972246E-03 | 0 | 5.792759E-05 | 0 | -8.670799E-05 | 0 | 3.297403E-06 |
| 9 | -4.238121E-04 | 0 | -4.277536E-04 | 0 | 1.775174E-04 | 0 | -1.956909E-05 |
| 10 | -4.234187E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -2.588535E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.325 | mm | 0.0173 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
