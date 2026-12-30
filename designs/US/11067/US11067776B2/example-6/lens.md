# Projection lens with an image inside, 18 elements, 1 mm, f/1.6

- lens: US11067776B2/example-6
- source: US11067776B2
- example: Example 6, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 71
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 18 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 115.1119 from surface 1.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.0711 | 0.7966 | 1.53158 / 55.08 | asphere |
| 2 | -9.0865 | 3.1509 | air | asphere |
| 3 | 17.338 | 0.4827 | 1.8919 / 37.13 |  |
| 4 | 4.2693 | 2.13 | air |  |
| 5 | 30.2566 | 0.2652 | 1.83481 / 42.72 |  |
| 6 | 4.7058 | 6.3795 | air |  |
| 7 | -19.0801 | 3.6197 | 1.48749 / 70.24 |  |
| 8 | -6.6984 | 0.4293 | air |  |
| 9 | 11.4965 | 0.9032 | 1.84666 / 23.78 |  |
| 10 | 27.4803 | 10.6548 | air |  |
| 11 | 12.2289 | 3.1529 | 1.6516 / 58.55 |  |
| 12 | -6.5651 | 0.2414 | 1.80518 / 25.42 |  |
| 13 | 6.8368 | 3.7202 | 1.497 / 81.61 |  |
| 14 | -9.2794 | 0.1207 | air |  |
| 15 | -8.8554 | 0.8497 | 1.51007 / 56.24 | asphere |
| 16 | -6.1696 | 11.1541 | air | asphere |
| 17 | 14.2294 | 2.4131 | 1.48749 / 70.24 |  |
| 18 | -188.9256 | 14.688 | air |  |
| 19 | -7.2767 | 1.2076 | 1.51007 / 56.24 | asphere |
| 20 | -7.2582 | 0.1207 | air | asphere |
| 21 | 17.7964 | 1.8657 | 1.83481 / 42.72 |  |
| 22 | -34.0082 | 6.1143 | air |  |
| 23 | -13.4046 | 0.2414 | 1.84666 / 23.78 |  |
| 24 | 6.7432 | 1.429 | 1.83481 / 42.72 |  |
| 25 | -9.9745 | 1.9103 | air |  |
| 26 | infinity | 1.7733 | air | stop |
| 27 | -3.7437 | 0.6035 | 1.8061 / 33.27 |  |
| 28 | 8.7032 | 1.452 | 1.60311 / 60.64 |  |
| 29 | -6.2654 | 0.4713 | air |  |
| 30 | 130.0358 | 2.2229 | 1.497 / 81.61 |  |
| 31 | -5.6738 | 0.048 | air |  |
| 32 | 10.8544 | 1.2997 | 1.80809 / 22.76 |  |
| 33 | -72.0101 | 2.0735 | air |  |
| 34 | infinity | 7.3131 | 1.51633 / 64.14 | plane plate |
| 35 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.451483576 | 3.245002218986E-02 | 1.701606852742E-03 | -1.868501519066E-03 | 1.414864001395E-04 | 3.765044458591E-05 | -5.168015467108E-06 | -4.286385373242E-07 | 9.461714565045E-08 | 1.715295060851E-09 | -9.844111532316E-10 | 1.308955347619E-11 | 6.019372582205E-12 | -1.924257436655E-13 | -2.026827961347E-14 | 9.097368646085E-16 | 2.842947432412E-17 | -1.601282503435E-18 | 3.674152717103E-21 |
| 2 | -6.000007583 | 4.076835246343E-02 | -1.483236560986E-02 | 8.729060267861E-03 | -3.296633767867E-03 | 5.627953260477E-04 | -1.700453025691E-05 | -7.037145856875E-06 | 7.905616964111E-07 | -3.54499895086E-08 | 7.559909247549E-09 | -5.123692368216E-10 | -1.106897333201E-10 | 2.59597636981E-12 | 3.472559809527E-12 | -4.842954854498E-13 | 2.681840429396E-14 | -6.060685148322E-16 | 2.703875655538E-18 |
| 15 | -6 | 3.193643961544E-19 | 7.306280244007E-04 | -3.422986123529E-04 | 1.58859562125E-04 | -4.44324173101E-05 | -6.809572480714E-06 | 4.716383222495E-06 | -5.268336548746E-07 | -7.310667651511E-09 | 1.716239397066E-08 | -1.707725421626E-08 | 2.704987841264E-09 | 9.076011648368E-10 | -1.949901557596E-10 | -1.948898734175E-11 | 4.873203180474E-12 | 1.565619644711E-13 | -4.323933236484E-14 |
| 16 | -0.378802983 | -3.364174382462E-19 | 1.853205905517E-03 | 7.360737875239E-04 | -2.326491044344E-04 | -6.775653071763E-05 | 2.903214177634E-05 | 4.72964022944E-06 | -2.714837553982E-06 | -2.26317801564E-07 | 1.600190165918E-07 | 6.876394380827E-09 | -5.715498438912E-09 | -1.256886734017E-10 | 1.198295478958E-10 | 1.25954309266E-12 | -1.35249521483E-12 | -5.330644359257E-15 | 6.331299722307E-15 |
| 19 | 0 | 0 | 1.152946366128E-03 | 4.28561931549E-04 | -1.905689321208E-04 | 2.794837316092E-06 | 2.626508622721E-05 | -5.848457596688E-06 | -1.4529906222E-06 | 5.83812407509E-07 | 2.550851923408E-08 | -2.772237721186E-08 | 9.032313028379E-10 | 7.156136462484E-10 | -5.266135357225E-11 | -9.658324080338E-12 | 9.636133386619E-13 | 5.342652179368E-14 | -6.333895506077E-15 |
| 20 | 0 | 5.372236474091E-20 | 1.171692505182E-03 | 5.957359881421E-05 | -3.522960799401E-05 | 1.245777471451E-05 | 9.280211750116E-07 | -1.144559627859E-06 | 2.998065856581E-08 | 4.936915906057E-08 | -2.062292582629E-09 | -1.313917722888E-09 | 4.038529796527E-11 | 2.271841080386E-11 | -1.791535974996E-13 | -2.344093726699E-13 | -3.921186772473E-15 | 1.078893922347E-15 | 4.095402679159E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
