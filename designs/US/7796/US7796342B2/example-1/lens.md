# Capsule endoscope objective, 4 elements, 1 mm, f/1.4

- lens: US7796342B2/example-1
- source: US7796342B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.4
- half_field_deg: 84
- wavelength_um: 0.5876
- reading: AI

## Description

A capsule endoscope objective by Fujifilm Corporation from the patent "Imaging lens system and
capsule endoscope". It has 4 elements and eight aspheric surfaces. The focal length is 1 mm at
f/1.4, with a half field of 84 degrees. It looks through the front cover of a capsule that is
swallowed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 19.4022 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.1884 | 1.4572 | 1.575 / 32.2 | front cover |
| 2 | 7.8196 | 6.2476 | air |  |
| 3 | -117.6982 | 0.3795 | 1.53039 / 55.2 | element 1, asphere |
| 4 | 1.5604 | 0.9144 | air | asphere |
| 5 | -3.3005 | 1.1967 | 1.53039 / 55.2 | element 2, asphere |
| 6 | -1.361 | 0.0054 | air | asphere |
| 7 | infinity | 1.123 | air | stop |
| 8 | -4.3483 | 1.289 | 1.53039 / 55.2 | element 3, asphere |
| 9 | -1.8179 | 0.1822 | air | asphere |
| 10 | 1.894 | 1.5094 | 1.53039 / 55.2 | element 4, asphere |
| 11 | -4.3858 | 0.1761 | air | asphere |
| 12 | infinity | 0.9927 | 1.5592 / 53.9 | cover glass |
| 13 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 6.4662E-03 | -1.0823E-03 | 1.2994E-03 | 1.277E-03 | -8.3443E-04 | -2.3103E-04 | 1.5397E-04 | 1.5083E-06 | 1.3272E-08 | 3.5637E-10 | 1.9565E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7193E-19 | 2.5909E-20 |
| 4 | -1 | 4.3222E-02 | 1.2853E-02 | 5.3203E-03 | -5.3685E-03 | -3.5806E-03 | 2.6181E-03 | 7.1885E-06 | 2.8852E-07 | 5.6322E-09 | 3.1396E-10 | 1.7236E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7193E-19 | 2.5909E-20 |
| 5 | -1 | -5.0859E-03 | -3.4693E-02 | -1.368E-02 | -3.1221E-02 | -4.7545E-03 | -3.3105E-03 | -6.5527E-06 | -4.0152E-08 | 5.7187E-09 | 3.1396E-10 | 1.7236E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7193E-19 | 2.5909E-20 |
| 6 | -1 | 5.8988E-03 | -1.7335E-02 | 1.1859E-02 | -1.8205E-02 | 4.2313E-03 | -2.8733E-04 | 1.9037E-06 | 1.0417E-07 | 5.7187E-09 | 3.1396E-10 | 1.7236E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7193E-19 | 2.5909E-20 |
| 8 | -1 | 2.128E-02 | 4.9107E-03 | 2.8814E-02 | -1.7732E-02 | 1.3438E-05 | -1.428E-03 | 3.4946E-04 | 4.5382E-07 | 5.7187E-09 | 3.1396E-10 | 1.7236E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7195E-19 | 2.5909E-20 |
| 9 | -1 | -2.3316E-02 | 2.6397E-03 | 2.5619E-03 | 4.5554E-04 | -3.3893E-04 | -8.8711E-04 | -5.6674E-04 | 1.5669E-07 | 5.7187E-09 | 3.1396E-10 | 1.7236E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7193E-19 | 2.5909E-20 |
| 10 | -1 | -2.7029E-02 | 5.8249E-03 | 2.6211E-04 | -3.8849E-03 | 1.9742E-03 | 7.5091E-05 | -6.1615E-04 | 7.6879E-05 | 3.0862E-07 | 3.168E-10 | 1.7236E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7193E-19 | 2.5909E-20 |
| 11 | -1 | 1.2528E-02 | -4.9044E-03 | 2.6159E-03 | -5.53E-04 | -7.6048E-04 | 7.9145E-05 | 4.1644E-04 | 1.119E-04 | 4.3744E-08 | 3.1388E-10 | 1.7236E-11 | 9.4627E-13 | 5.195E-14 | 2.8521E-15 | 1.5658E-16 | 8.5961E-18 | 4.7193E-19 | 2.5909E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 19.4022 mm | 0 | mm | 0.15 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the object as surface 1. It is a sphere with the radius 28.2332 mm. So surface 1
  here is surface 2 of the patent, and so on.
- The aspheric surfaces have odd terms too.
- The numbers are scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
