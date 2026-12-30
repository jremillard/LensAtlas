# Projection lens with an image inside, 20 elements, 1 mm, f/1.6

- lens: US11125987B2/example-5
- source: US11125987B2
- example: Example 5, in text.md
- type: projection lens
- elements: 20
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
projection display device, and imaging apparatus". It has 20 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/1.6, with a half field of 71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 115.4 from surface 1.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.8885 | 0.7987 | 1.53158 / 55.08 | asphere |
| 2 | -8.8816 | 2.2268 | air | asphere |
| 3 | 15.5088 | 0.3875 | 1.834 / 37.16 |  |
| 4 | 4.8233 | 2.2428 | air |  |
| 5 | 26.0296 | 0.2662 | 1.83481 / 42.72 |  |
| 6 | 4.1778 | 3.3693 | air |  |
| 7 | -8.8193 | 1.8266 | 1.48749 / 70.44 |  |
| 8 | -16.0804 | 0.6212 | air |  |
| 9 | -33.8148 | 1.7836 | 1.51742 / 52.43 |  |
| 10 | -13.0937 | 3.3579 | air |  |
| 11 | -11.863 | 1.1831 | 1.48749 / 70.44 |  |
| 12 | -6.9521 | 1.8152 | air |  |
| 13 | 12.727 | 0.8291 | 1.84666 / 23.78 |  |
| 14 | 40.5743 | 9.6921 | air |  |
| 15 | 9.7552 | 3.1757 | 1.58913 / 61.13 |  |
| 16 | -8.3261 | 0.3242 | 1.84666 / 23.78 |  |
| 17 | 6.5102 | 3.9088 | 1.497 / 81.61 |  |
| 18 | -8.8116 | 0.1724 | air |  |
| 19 | -8.3956 | 0.7523 | 1.51007 / 56.24 | asphere |
| 20 | -5.9365 | 11.4194 | air | asphere |
| 21 | 12.015 | 1.5479 | 1.6968 / 55.53 |  |
| 22 | 32.1182 | 12.0457 | air |  |
| 23 | -6.5138 | 0.9398 | 1.51007 / 56.24 | asphere |
| 24 | -6.5221 | 0.8337 | air | asphere |
| 25 | 25.1191 | 1.8691 | 1.804 / 46.58 |  |
| 26 | -20.4912 | 4.5564 | air |  |
| 27 | -21.7666 | 1.2682 | 1.7725 / 49.60 |  |
| 28 | -5.4219 | 0.2453 | 1.80518 / 25.46 |  |
| 29 | -10.1774 | 2.8978 | air |  |
| 30 | infinity | 0.442 | air | stop |
| 31 | -4.2398 | 0.2322 | 1.80518 / 25.46 |  |
| 32 | 8.421 | 0.0072 | air |  |
| 33 | 8.5436 | 1.6528 | 1.58913 / 61.13 |  |
| 34 | -6.6405 | 2.5302 | air |  |
| 35 | -46.7913 | 1.4655 | 1.58913 / 61.13 |  |
| 36 | -6.6102 | 0.599 | air |  |
| 37 | 10.5707 | 1.2664 | 1.80518 / 25.46 |  |
| 38 | -103.7881 | 2.0282 | air |  |
| 39 | infinity | 7.3345 | 1.51633 / 64.14 | plane plate |
| 40 | infinity | 0.0416 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.593639718 | 3.50248915E-02 | 8.53592613E-04 | -2.0156605E-03 | 2.05559867E-04 | 3.87876403E-05 | -7.25923346E-06 | -3.56743919E-07 | 1.33069529E-07 | -7.17815446E-10 | -1.39608216E-09 | 4.73631367E-11 | 8.56448041E-12 | -4.51233066E-13 | -2.82971595E-14 | 1.94741162E-15 | 3.45884315E-17 | -3.3498103E-18 | 2.26665277E-20 |
| 2 | -5.79844298 | 4.40445347E-02 | -1.75381621E-02 | 1.00784844E-02 | -3.84304544E-03 | 6.87336749E-04 | -2.44544265E-05 | -9.2137584E-06 | 1.1610839E-06 | -4.82552122E-08 | 9.27995684E-09 | -8.47189477E-10 | -1.46928026E-10 | 5.05627843E-12 | 5.60927653E-12 | -8.50116053E-13 | 4.96941897E-14 | -1.12508757E-15 | 2.77975882E-18 |
| 19 | -4.53911919 | 0 | 3.38179556E-03 | -3.3693914E-03 | 1.46399759E-03 | 1.9618388E-04 | -3.54839169E-04 | 6.16180357E-05 | 2.68690393E-05 | -1.05598662E-05 | -6.672617E-08 | 5.98536923E-07 | -8.40831384E-08 | -1.00050791E-08 | 3.64656754E-09 | -1.98429948E-10 | -3.98691856E-11 | 6.04565418E-12 | -2.3431966E-13 |
| 20 | -1.433005642 | 0 | 2.08193281E-03 | 1.1837178E-03 | -1.11031285E-03 | 2.04927482E-04 | 1.86861029E-04 | -8.58543909E-05 | -1.00991955E-05 | 1.04057601E-05 | -2.84574633E-07 | -6.34179618E-07 | 5.76759852E-08 | 2.11405826E-08 | -2.6958125E-09 | -3.67782688E-10 | 5.58366815E-11 | 2.61387272E-12 | -4.43344625E-13 |
| 23 | 0 | 0 | 1.87923261E-03 | 4.6538352E-04 | -2.04195895E-04 | 1.75145117E-05 | 2.19755962E-05 | -9.82243934E-06 | -4.95542464E-07 | 1.06074933E-06 | -8.28508032E-08 | -5.83960632E-08 | 7.79197342E-09 | 1.78300238E-09 | -2.94595347E-10 | -2.8557394E-11 | 5.33517499E-12 | 1.86919431E-13 | -3.80344535E-14 |
| 24 | 0 | 0 | 1.66196442E-03 | 3.13186943E-04 | -1.53017178E-04 | 2.251673E-05 | 2.05826863E-05 | -9.85153713E-06 | -8.30906259E-07 | 1.14163854E-06 | -5.70453149E-08 | -6.56353533E-08 | 7.05892947E-09 | 2.02813918E-09 | -2.83670021E-10 | -3.21802836E-11 | 5.19113419E-12 | 2.06060826E-13 | -3.65475188E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Misprint corrected: A11 of surface 2 is printed as +4.82552122E-08. With the minus sign, as in
  examples 4 and 6, the picture is sharp over the whole field; with the printed sign it is not.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
