# Projection lens with an image inside, 19 elements, 1 mm, f/1.61

- lens: US11067776B2/example-2
- source: US11067776B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.61
- half_field_deg: 70.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.61, with a half field of 70.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 115.0101 from surface 1.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.7585 | 0.7957 | 1.53158 / 55.08 | asphere |
| 2 | -8.0401 | 3.3948 | air | asphere |
| 3 | 15.8695 | 0.3858 | 1.834 / 37.16 |  |
| 4 | 4.5335 | 2.07 | air |  |
| 5 | 18.0974 | 0.2652 | 1.83481 / 42.72 |  |
| 6 | 4.1421 | 5.4106 | air |  |
| 7 | -7.2951 | 2.3605 | 1.62041 / 60.29 |  |
| 8 | -15.611 | 0.4756 | air |  |
| 9 | -128.7318 | 1.6926 | 1.5168 / 64.20 |  |
| 10 | -7.1807 | 0.7883 | air |  |
| 11 | 13.3958 | 0.8174 | 1.80518 / 25.45 |  |
| 12 | 60.2272 | 10.0061 | air |  |
| 13 | 12.898 | 3.0235 | 1.58913 / 61.13 |  |
| 14 | -6.7651 | 0.2532 | 1.80518 / 25.45 |  |
| 15 | infinity | 0.0482 | air |  |
| 16 | 40.8735 | 0.2725 | 1.84667 / 23.79 |  |
| 17 | 6.8138 | 3.6697 | 1.497 / 81.61 |  |
| 18 | -9.824 | 0.1929 | air |  |
| 19 | -10.8537 | 1.0054 | 1.51007 / 56.24 | asphere |
| 20 | -6.1972 | 14.6017 | air | asphere |
| 21 | 34.4539 | 2.6522 | 1.5168 / 64.20 |  |
| 22 | -16.2418 | 10.7126 | air |  |
| 23 | -6.8147 | 0.9644 | 1.51007 / 56.24 | asphere |
| 24 | -6.3627 | 4.6076 | air | asphere |
| 25 | 15.7589 | 2.5437 | 1.8061 / 40.93 |  |
| 26 | -7.7281 | 0.3544 | 1.80518 / 25.45 |  |
| 27 | -21.5317 | 4.3617 | air |  |
| 28 | infinity | 0.6679 | air | stop |
| 29 | -4.7407 | 0.2893 | 1.84667 / 23.79 |  |
| 30 | 13.3495 | 0.0574 | air |  |
| 31 | 20.5821 | 1.5986 | 1.48749 / 70.39 |  |
| 32 | -5.8117 | 2.2568 | air |  |
| 33 | infinity | 1.7264 | 1.48749 / 70.39 |  |
| 34 | -6.3292 | 0.094 | air |  |
| 35 | 9.9398 | 1.3165 | 1.80518 / 25.45 |  |
| 36 | infinity | 2.1041 | air |  |
| 37 | infinity | 7.2377 | 1.5168 / 64.20 | plane plate |
| 38 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.559309758 | 3.818152136777E-02 | 8.955457650633E-04 | -2.093264598623E-03 | 1.91946363651E-04 | 4.087209244613E-05 | -6.560155665836E-06 | -4.331127611294E-07 | 1.18095794882E-07 | 1.046004163784E-09 | -1.231691858028E-09 | 2.488259729741E-11 | 7.619629721181E-12 | -2.90451204784E-13 | -2.603132485438E-14 | 1.332955822616E-15 | 3.648354684847E-17 | -2.363102397354E-18 | 7.988019927906E-21 |
| 2 | -3.556658727 | 4.627007828465E-02 | -1.605773668809E-02 | 9.754938231208E-03 | -3.740551644934E-03 | 6.447058302961E-04 | -2.033068948521E-05 | -8.160835907581E-06 | 9.830687764736E-07 | -5.375047730516E-08 | 9.686687955545E-09 | -5.376218850489E-10 | -1.494240680715E-10 | 2.347754419692E-12 | 4.889295105059E-12 | -6.88653561212E-13 | 3.918158969827E-14 | -9.182613961294E-16 | 4.367917763341E-18 |
| 19 | -4.339548251 | 0 | -2.49891066581E-04 | 2.395028631716E-04 | 1.295531524626E-04 | -2.469518706831E-04 | 4.23729879461E-05 | 3.152925784996E-05 | -9.169397653509E-06 | -1.903702775213E-06 | 7.620087484988E-07 | 6.093046230289E-08 | -3.422347836854E-08 | -9.649786561674E-10 | 8.884588960874E-10 | 4.946323833261E-12 | -1.284503489121E-11 | 2.197401454678E-14 | 8.272070814561E-14 |
| 20 | -0.278072636 | 0 | 5.028801140542E-04 | 9.192092095836E-04 | -1.319436268683E-04 | -1.822686333763E-04 | 3.513562993986E-05 | 2.268051805613E-05 | -5.002510178664E-06 | -1.763693995016E-06 | 4.084159082068E-07 | 8.631401152011E-08 | -2.02343117995E-08 | -2.58938498415E-09 | 6.104357704782E-10 | 4.34059065567E-11 | -1.039247727115E-11 | -3.105541993297E-13 | 7.678698576684E-14 |
| 23 | 0.006607721 | 0 | 1.09515225013E-03 | 3.278310230919E-04 | -7.873437606356E-05 | -2.911835195199E-05 | 1.675479449721E-05 | -7.872379797434E-07 | -1.213649987431E-06 | 2.585978268356E-07 | 2.719153598058E-08 | -1.678120378143E-08 | 1.007848085468E-09 | 5.209615055493E-10 | -7.247850527207E-11 | -8.06398585144E-12 | 1.581305207016E-12 | 5.005942176497E-14 | -1.243131588608E-14 |
| 24 | -0.015892581 | 0 | 1.092767251833E-03 | 8.08189157093E-05 | 4.824493977934E-05 | -1.983951411762E-05 | -9.916649583671E-06 | 5.063150256056E-06 | 5.055400004318E-07 | -5.039070663446E-07 | 5.287890782622E-09 | 2.631469737828E-08 | -1.546268241552E-09 | -7.704143873876E-10 | 6.558832384178E-11 | 1.201567519197E-11 | -1.217602576736E-12 | -7.789340589649E-14 | 8.738184397226E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
