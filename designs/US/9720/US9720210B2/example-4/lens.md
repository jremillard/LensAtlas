# Miniature camera lens, 6 elements, 6.717 mm, f/1.6

- lens: US9720210B2/example-4
- source: US9720210B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.717
- f_number: 1.6
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
6.717 mm at f/1.6, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.194 | air | stop |
| 2 | 3.52785 | 1.503 | 1.54436 / 56.03 | element 1, asphere |
| 3 | -121.73497 | 0.149 | air | asphere |
| 4 | 13.33253 | 0.313 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 4.26391 | 0.539 | air | asphere |
| 6 | 7.53054 | 0.874 | 1.54436 / 56.03 | element 3, asphere |
| 7 | 1535.8584 | 0.778 | air | asphere |
| 8 | -4.64046 | 0.786 | 1.54436 / 56.03 | element 4, asphere |
| 9 | -1.89538 | 0.098 | air | asphere |
| 10 | -10.97566 | 0.744 | 1.6335 / 23.62 | element 5, asphere |
| 11 | 29.77009 | 0.456 | air | asphere |
| 12 | 25.04521 | 1.035 | 1.54436 / 56.03 | element 6, asphere |
| 13 | 2.88859 | 0.717 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.575 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.749293 | 1.3473556E-16 | -7.9490842E-04 | -5.5395615E-02 | 1.559717E-01 | -1.8398785E-01 | 8.0600009E-02 | 2.4570483E-02 |
| 3 | -5.4523794 | 1.9703955E-13 | 2.710675E-02 | -3.5858845E-01 | 1.06334E+00 | -1.7458291E+00 | 1.829433E+00 | -1.2585091E+00 |
| 4 | -336.32739 | 3.4225031E-15 | -6.6721239E-02 | 3.586121E-03 | 1.2541231E-01 | -1.3535614E-01 | 5.2987427E-02 | 7.0893638E-03 |
| 5 | -20.202039 | 6.4935388E-15 | -4.1256139E-02 | 8.1854199E-02 | -2.0318098E-01 | 4.1150814E-01 | -4.0369085E-01 | 1.5205066E-01 |
| 6 | 4.9728917 | 2.358154E-14 | -2.1516171E-01 | 1.478919E+00 | -4.6499579E+00 | 7.6031993E+00 | -6.3614085E+00 | 1.5261219E+00 |
| 7 | 17.174546 | 5.0663201E-14 | -7.537473E-02 | 2.6866136E-01 | -4.2585234E-01 | 1.5953502E-01 | 4.0381156E-01 | -6.2372122E-01 |
| 8 | -165.30053 | 2.1071272E-16 | -2.5045592E-01 | 2.4077402E-01 | 9.897584E-02 | -2.6831136E-01 | 1.1255431E-01 | 4.231531E-02 |
| 9 | -1.16789934 | 1.8594889E-16 | 7.0136244E-02 | 5.8927574E-02 | -1.8361406E-01 | 1.4421658E-01 | -5.0387392E-02 | 7.1682943E-03 |
| 10 | -4.2013726 | 1.4974239E-14 | 1.6173242E-01 | -6.352726E-02 | -9.5889148E-02 | 7.8334555E-02 | 6.8413364E-04 | -2.5754116E-02 |
| 11 | -6.6426851 | 1.7249627E-15 | 9.2890645E-02 | -3.1245795E-02 | -4.2435686E-02 | 2.3142757E-02 | 1.2965041E-03 | -2.3025331E-03 |
| 12 | -26.64741 | 5.3421885E-16 | 5.9734892E-02 | -6.740385E-02 | 7.7734709E-03 | 9.4150947E-03 | -2.0932019E-03 | -8.5445824E-04 |
| 13 | -4.4503748 | -4.0144413E-17 | 4.3393321E-03 | -1.9497421E-02 | 3.151932E-03 | 3.8281703E-03 | -1.143593E-03 | -2.267602E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -3.2850226E-02 | 1.3179123E-04 | 9.081555E-03 | -2.3119816E-03 | -9.7796798E-04 | 5.4319696E-04 | -7.133665E-05 |
| 3 | 5.8100196E-01 | -2.2260818E-01 | 1.1749884E-01 | -7.0005317E-02 | 2.8038399E-02 | -6.109401E-03 | 5.5343932E-04 |
| 4 | -1.1514212E-02 | -1.133896E-03 | 5.3541584E-04 | 4.2958983E-03 | -3.5238558E-03 | 1.0780419E-03 | -1.2040888E-04 |
| 5 | 1.424777E-02 | -6.877362E-03 | -9.698567E-03 | -9.5365172E-03 | 1.5137805E-02 | -6.1749264E-03 | 8.4921016E-04 |
| 6 | 1.709041E+00 | -1.3295397E+00 | -2.9532906E-02 | 4.1194845E-01 | -1.9931592E-01 | 3.9555646E-02 | -2.8105295E-03 |
| 7 | 3.4474978E-01 | -4.2012648E-02 | -2.5994051E-02 | -3.8650073E-03 | 1.1769188E-02 | -4.2405199E-03 | 4.9404565E-04 |
| 8 | -4.6020684E-02 | 7.329571E-03 | 3.5513588E-03 | -9.2510876E-04 | -2.9265252E-04 | 1.3502866E-04 | -1.4718922E-05 |
| 9 | -2.155519E-03 | 2.2011275E-03 | -7.7570394E-04 | 9.9217419E-05 | -1.9278737E-05 | 8.3701732E-06 | -1.1036928E-06 |
| 10 | 1.220054E-02 | -7.2337824E-04 | -9.6746915E-04 | 1.2399172E-04 | 9.9357004E-05 | -3.3888267E-05 | 3.2153519E-06 |
| 11 | -2.3708312E-04 | 3.2634389E-04 | -5.1438587E-05 | 3.9387016E-07 | -1.086092E-06 | 4.8870453E-07 | -4.5722808E-08 |
| 12 | 3.6069281E-04 | -2.5053048E-05 | -1.3903507E-06 | -1.3064658E-06 | -3.5669127E-08 | 1.4059309E-07 | -1.7657225E-08 |
| 13 | 1.212258E-04 | -7.6507319E-06 | -1.8811167E-06 | 1.7479769E-07 | -1.9084402E-08 | 9.4768793E-09 | -9.1599907E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.717 | mm | 0.0269 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.43 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
