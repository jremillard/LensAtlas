# Projection lens with an image inside, 14 elements, 3.6 mm, f/1.79

- lens: US10509212B2/example-3
- source: US10509212B2
- example: Example 3, in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 1.79
- half_field_deg: 71.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 14 elements with 4 aspheric surfaces. The
focal length is 3.6 mm at f/1.79, with a half field of 71.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.1114 | 5.5829 | 1.53158 / 55.08 | asphere |
| 2 | -13.829 | 4.1297 | air | asphere |
| 3 | 71.3536 | 1.9083 | 1.741 / 52.64 |  |
| 4 | 15.4106 | 17.6055 | air |  |
| 5 | -33.0583 | 5.6157 | 1.62041 / 60.29 |  |
| 6 | 34.2353 | 7.889 | air |  |
| 7 | 68.9951 | 8.7488 | 1.83481 / 42.72 |  |
| 8 | -50.9127 | 5.036 | air |  |
| 9 | 62.1366 | 3.5521 | 1.6779 / 55.34 |  |
| 10 | 393.2083 | 33.6664 | air |  |
| 11 | 55.069 | 17.7273 | 1.59282 / 68.62 |  |
| 12 | -22.9498 | 1.3001 | 1.64769 / 33.84 |  |
| 13 | 24.4061 | 19.9654 | 1.53775 / 74.70 |  |
| 14 | -63.4478 | 4.4005 | air |  |
| 15 | -57.9178 | 4.6103 | 1.51007 / 56.24 | asphere |
| 16 | -30.8469 | 28.3705 | air | asphere |
| 17 | 76.5959 | 12.4359 | 1.84666 / 23.78 |  |
| 18 | 300.8261 | 172.6316 | air |  |
| 19 | 130.245 | 12 | 1.691 / 54.82 |  |
| 20 | -197.5014 | 90.001 | air |  |
| 21 | 46.1134 | 8.0101 | 1.71299 / 53.87 |  |
| 22 | -30.9987 | 1.0884 | 1.84666 / 23.78 |  |
| 23 | 108.0262 | 26.4147 | air |  |
| 24 | 47.851 | 5.8238 | 1.84666 / 23.78 |  |
| 25 | -165.852 | 9.1 | air |  |
| 26 | infinity | 25 | 1.51633 / 64.14 | plane plate |
| 27 | infinity | 0.3210773 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.4998645 | 2.3762232E-03 | -6.114973E-05 | -4.0116307E-06 | 2.4771547E-07 | 9.1950205E-10 | -3.3186788E-10 | 3.0641927E-12 | 2.5714782E-13 | -4.0005841E-15 | -1.2380637E-16 | 2.3372356E-18 | 3.7671013E-20 | -7.432338E-22 | -7.0549813E-24 | 1.2440029E-25 | 7.4317618E-28 | -8.588299E-30 | -3.3744833E-32 |
| 2 | -1.009640016 | 2.6717237E-03 | -1.2900063E-04 | 4.7996624E-05 | -6.1716736E-06 | 3.5731925E-07 | -9.8779365E-09 | 1.2429338E-10 | 3.5288449E-13 | -3.1843888E-13 | 1.9336626E-14 | -1.3385058E-16 | -1.9096579E-17 | 4.8428958E-19 | -5.3780432E-23 | 2.9586799E-23 | -7.0855671E-24 | 1.6294892E-25 | -1.1603482E-27 |
| 15 | -1.10404666 | -3.4269866E-04 | 1.4048146E-04 | -9.8948805E-06 | 2.566618E-08 | 2.2906814E-08 | -6.0656628E-10 | -3.3697665E-11 | 1.179589E-12 | 2.7703398E-14 | -1.1547319E-15 | -1.2665647E-17 | 6.6038503E-19 | 3.1038928E-21 | -2.2243501E-22 | -3.518577E-25 | 4.0860778E-26 | 1.0681142E-29 | -3.1564791E-30 |
| 16 | 0.4927654 | -2.5163964E-04 | 1.1290776E-04 | -2.6930068E-06 | -5.184259E-07 | 3.6944288E-08 | 5.269753E-10 | -1.455984E-10 | 2.6766407E-12 | 2.6494214E-13 | -9.5449401E-15 | -2.5760154E-16 | 1.3837823E-17 | 1.3749127E-19 | -1.0566164E-20 | -3.7393883E-23 | 4.1752703E-24 | 3.8886791E-27 | -6.7391314E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | Table 7 |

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
