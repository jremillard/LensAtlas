# Miniature camera lens, 5 elements, 3.02 mm, f/2.4

- lens: US10088653B2/example-3
- source: US10088653B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.4
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.02 mm at f/2.4, with a half field
of 43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1159 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.025 | 0.4542 | 1.5 / 81.6 | element 1, asphere |
| 2 | 2.6793 | 0.2029 | air | asphere |
| 3 | -104.8794 | 0.2181 | 1.54 / 56.1 | element 2, asphere |
| 4 | -129.8826 | 0.2676 | air | asphere |
| 5 | -93.4349 | 0.2304 | 1.64 / 23.5 | element 3, asphere |
| 6 | 4.7341 | 0.299 | air | asphere |
| 7 | 3.1085 | 0.6616 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.1554 | 0.2625 | air | asphere |
| 9 | -0.7483 | 0.24 | 1.54 / 56.1 | element 5, asphere |
| 10 | 104.9499 | 0.2053 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.3336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2677 | 9.7353E-02 | 1.0074E+00 | -7.7248E+00 | 3.879E+01 | -1.1033E+02 | 1.6383E+02 | -9.705E+01 |
| 2 | -24.5399 | 1.8095E-01 | -3.3139E-01 | -7.8232E-01 | 7.2783E+00 | -2.6911E+01 | 4.0538E+01 | -1.7702E+01 |
| 3 | 100 | -2.8979E-01 | 1.3222E+00 | -1.4316E+01 | 7.5042E+01 | -2.2518E+02 | 3.3504E+02 | -1.6741E+02 |
| 4 | 100 | -2.0468E-01 | -6.6591E-01 | 8.5841E+00 | -5.3158E+01 | 1.7444E+02 | -2.9414E+02 | 2.0961E+02 |
| 5 | -400 | -6.8513E-01 | 5.4802E-01 | 5.7675E-01 | -1.113E+01 | 3.6277E+01 | -5.3219E+01 | 2.867E+01 |
| 6 | -1.1513 | -6.7714E-01 | 9.9508E-01 | -1.89E+00 | 2.4715E+00 | -1.5768E+00 | 4.3782E-01 | -4.8033E-02 |
| 7 | -3.2512 | -2.1812E-01 | 2.1624E-01 | -2.7753E-01 | 1.4636E-01 | -1.8615E-02 | -6.2078E-03 | 1.3503E-03 |
| 8 | -7.6453 | -3.9352E-01 | 7.2179E-01 | -6.508E-01 | 3.2096E-01 | -8.851E-02 | 1.2707E-02 | -7.3656E-04 |
| 9 | -1.1698 | 2.2105E-01 | -5.2882E-02 | 6.0808E-03 | -3.4482E-04 | 8.7561E-06 | 4.9658E-08 | 2.6372E-08 |
| 10 | 100 | 1.8697E-02 | -2.661E-02 | 6.3912E-03 | -6.3345E-04 | 2.5448E-05 | -9.4839E-07 | -5.0732E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -1001.1 | mm | 8.01 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | -6.98 | mm | 0.0558 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.63 | mm | 0.013 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.36 | mm | 0.0109 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated -1012),
  `f_element4` (calculated 1.6496), `f_element5` (calculated -1.37484). The patent means something
  else, or the number was misread.
- The paraxial focus is up to 0.07 mm in front of the printed image plane. The indices are printed
  with two decimals only, which explains it.
