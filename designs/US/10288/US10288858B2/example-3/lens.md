# Projection zoom lens with an image inside, 24 elements, 5.68 to 6.23 mm, f/1.99

- lens: US10288858B2/example-3
- source: US10288858B2
- example: Example 3, in text.md
- type: projection lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.68 to 6.23
- f_number: 1.99
- half_field_deg: 68.8 to 66.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens having a first
optical system formed on a magnification side, and a second optical system formed on the reduction
side, with an intermediate image formed therebetween, projection display device, and imaging
apparatus using the same". It has 24 elements with 6 aspheric surfaces. The focal length is 5.68 to
6.23 mm at f/1.99, with a half field of 68.8 to 66.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 33. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 | d22 | d24 | d45 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.68 | 1.99 | 68.8 | 3.51 | 51.4 | 10.41 | 1.56 | 1.646044 |
| 2 | 6.23 | 1.99 | 66.7 | 0.63 | 48.23 | 14.07 | 3.96 | 1.62429 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.3549 | 4.5423 | 1.491 / 57.58 | asphere |
| 2 | -5065.37 | 5.9902 | air | asphere |
| 3 | 80.9847 | 2.901 | 1.67289 / 57.84 |  |
| 4 | 31.1782 | 11.0876 | air |  |
| 5 | 97.8819 | 2.0995 | 1.87193 / 39.80 |  |
| 6 | 21.6735 | 12.0505 | air |  |
| 7 | -289.0575 | 1.6009 | 1.53775 / 74.70 |  |
| 8 | 134.9108 | 3.0401 | air |  |
| 9 | 37.9607 | 5.9955 | 1.497 / 81.54 | asphere |
| 10 | 35.1417 | 3.7688 | air | asphere |
| 11 | -332.3341 | 6.4602 | 1.84666 / 23.78 |  |
| 12 | -296.9769 | d12 | air |  |
| 13 | 160.5621 | 5.0435 | 1.66658 / 57.80 |  |
| 14 | -78.2672 | 0.4009 | air |  |
| 15 | 137.7917 | 3.0005 | 1.53775 / 74.70 |  |
| 16 | -247.4245 | d16 | air |  |
| 17 | 88.9585 | 9.5795 | 1.66912 / 58.04 |  |
| 18 | -63.1975 | 0.271 | air |  |
| 19 | 84.9746 | 14.8103 | 1.6417 / 59.32 |  |
| 20 | -33.79 | 1.3076 | 1.76182 / 26.52 |  |
| 21 | 35.1789 | 12.7344 | 1.497 / 81.54 |  |
| 22 | 2804.1075 | d22 | air |  |
| 23 | -49.2178 | 4.1449 | 1.84666 / 23.78 | asphere |
| 24 | -46.9466 | d24 | air | asphere |
| 25 | 185.4147 | 16.4474 | 2.00178 / 19.32 |  |
| 26 | -39.2914 | 5.3619 | 1.99984 / 18.38 |  |
| 27 | -167.0131 | 24.9991 | air |  |
| 28 | 80.6589 | 2.1255 | 1.86759 / 40.72 |  |
| 29 | 29.1257 | 16.5628 | 1.80518 / 25.46 |  |
| 30 | 100.594 | 58.9828 | air |  |
| 31 | 187.0421 | 8.0396 | 1.84666 / 23.78 |  |
| 32 | -116.9031 | 67.9077 | air |  |
| 33 | 30.2047 | 4.1094 | 1.84037 / 43.83 |  |
| 34 | 396.8352 | 1.3786 | air |  |
| 35 | -1600.5607 | 1.201 | 1.5997 / 38.05 |  |
| 36 | 20.8952 | 9.2315 | air |  |
| 37 | -23.0272 | 1.201 | 1.80518 / 25.46 |  |
| 38 | 114.238 | 6.273 | 1.53775 / 74.70 |  |
| 39 | -28.2632 | 0.2002 | air |  |
| 40 | 95.2262 | 7.7187 | 1.497 / 81.54 |  |
| 41 | -35.5043 | 27.9785 | air |  |
| 42 | 56.1707 | 14.7266 | 1.89286 / 20.36 |  |
| 43 | 1347.2328 | 13.1 | air |  |
| 44 | infinity | 32.3 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | d45 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.294816 | 3.8495583E-04 | 1.7093955E-05 | -1.1419364E-06 | 1.764696E-08 | 3.6676536E-10 | -1.6315028E-11 | 6.5869236E-14 | 6.2753375E-15 | -1.0417214E-16 | -6.8315011E-19 | 3.0068761E-20 | -1.1860419E-22 | -2.8017814E-24 | 2.3349391E-26 | 0 |
| 2 | -221877.09 | 8.342233E-04 | -1.6972515E-04 | 3.380906E-05 | -4.7388093E-06 | 4.6523031E-07 | -3.2487696E-08 | 1.6432282E-09 | -6.0923114E-11 | 1.6576225E-12 | -3.2718403E-14 | 4.5561276E-16 | -4.2406242E-18 | 2.3658302E-20 | -5.9792079E-23 | 0 |
| 9 | 0 | 0 | -5.3337724E-05 | -2.1633597E-07 | 4.204106E-07 | -1.9976629E-08 | -1.1634782E-09 | 1.1691898E-10 | -6.2289505E-13 | -1.7773914E-13 | 4.3864774E-15 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -5.4366593E-05 | 2.8117472E-06 | 9.3637861E-08 | -1.8225813E-08 | 3.4854173E-10 | 4.5037726E-11 | -1.6734619E-12 | -3.967881E-14 | 1.886923E-15 | 0 | 0 | 0 | 0 | 0 |
| 23 | 0 | 2.8413466E-20 | 6.46863E-06 | -5.4702603E-07 | 1.3660452E-08 | -3.9280151E-09 | 2.1620998E-10 | 9.7121149E-12 | -1.4127123E-12 | 2.9197135E-14 | 2.5948482E-15 | -1.2403146E-16 | -1.7305295E-18 | 1.4738956E-19 | 3.0568342E-22 | -5.8630219E-23 |
| 24 | 0 | 0 | 1.4247929E-05 | -1.1097802E-06 | 6.4593671E-08 | -2.5927254E-09 | -1.7695249E-10 | 1.7291644E-11 | 6.0787056E-14 | -3.3286021E-14 | 1.5820836E-16 | 3.2637351E-17 | -1.4542159E-19 | -1.6509745E-20 | 3.4204453E-23 | 3.3936482E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.68 | mm | 0.0227 | printed | Table 7 |
| f_2 | focal length | position 2 | 6.23 | mm | 0.0249 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
