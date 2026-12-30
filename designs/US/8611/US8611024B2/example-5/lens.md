# Fisheye lens, 4 elements, 0.842 mm, f/2.8

- lens: US8611024B2/example-5
- source: US8611024B2
- example: Example 5, in text.md
- type: fisheye lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.842
- f_number: 2.8
- half_field_deg: 104.9
- wavelength_um: 0.54607
- reading: AI

## Description

A fisheye lens by Fujifilm for cars and security cameras. It has 4 elements; three are plastic with
aspheric surfaces. It sees more than a half sphere: 209.8 degrees in all.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at the e line (546.07 nm), Abbe number at the d line, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 104.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.9364 | 1.1 | 1.77620 / 49.6 | element 1 |
| 2 | 3.6321 | 2.1256 | air |  |
| 3 | -1.7446 | 1.1 | 1.53340 / 55.4 | element 2, asphere |
| 4 | -3.242 | 0.4439 | air | asphere |
| 5 | 8.4795 | 2.1063 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -13.8563 | 0.4223 | air | asphere |
| 7 | infinity | 0.178 | air | stop |
| 8 | 20.0749 | 2.1437 | 1.53340 / 55.4 | element 4, asphere |
| 9 | -0.9002 | 1.681 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.46877E-01 | -7.26105E-02 | 7.05188E-03 | -1.34442E-03 | -2.69179E-04 | 2.65099E-04 | -9.89305E-06 | 3.25044E-06 | 1.50832E-06 | -9.07979E-07 | -1.32024E-07 | -3.52506E-08 | -3.83857E-09 | 5.44391E-09 | 2.46679E-09 | -1.10011E-11 | -5.07758E-10 | 9.40593E-11 |
| 4 | -1 | 7.83901E-01 | -1.7332E-01 | 4.82736E-02 | 7.64738E-02 | -4.28806E-02 | -5.37972E-02 | -3.67931E-02 | 2.70183E-02 | 8.49271E-03 | 1.41424E-03 | -3.81721E-04 | -7.21754E-05 | -2.76857E-05 | -1.23784E-04 | -3.78068E-04 | 9.73669E-05 | 1.56157E-05 | 9.18901E-06 |
| 5 | -1 | 4.19933E-01 | 2.93796E-02 | -3.08134E-01 | 2.14216E-01 | 1.15872E-02 | -1.69367E-02 | -3.69744E-02 | 7.6074E-03 | 3.99495E-03 | 3.1333E-03 | 1.01323E-03 | -9.09443E-04 | -8.22372E-04 | -1.34055E-04 | 6.9372E-05 | 1.2835E-04 | 7.6694E-05 | -5.47674E-05 |
| 6 | -1 | 2.64421E-02 | 1.1615E-01 | -1.98264E-01 | 1.22965E-01 | 1.16584E-01 | -6.88641E-02 | -3.00358E-01 | -2.78677E-02 | 2.24025E-01 | 4.29678E-01 | -3.94605E-01 | -1.63634E-01 | 3.30412E-01 | -2.11173E-01 | -1.01569E-01 | 1.03696E-01 | 8.89116E-02 | -5.54801E-02 |
| 8 | -1 | -3.23146E-01 | 2.88625E+00 | -1.31858E+01 | 1.74418E+01 | 2.64518E+01 | 4.5641E+01 | -5.52301E+02 | 4.6856E+02 | 9.96175E+02 | -1.75874E+02 | -1.22185E+02 | -2.66072E+03 | -1.53693E+04 | 2.16469E+04 | 3.39282E+04 | -9.60204E+03 | -1.06124E+05 | 8.07079E+04 |
| 9 | -1 | 2.01514E-01 | -6.97843E-01 | 9.22392E-01 | -3.33817E-01 | -6.56894E-02 | -1.8239E-01 | 9.92572E-02 | 1.70591E-01 | -6.74609E-02 | -1.01153E-02 | -1.57549E-02 | -2.94428E-02 | 1.3737E-02 | 2.62003E-02 | -1.52445E-02 | 2.71544E-03 | -9.77084E-04 | 1.65684E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.842 | mm | 0.00337 | printed | table 17 |
| bf | paraxial image distance from the last surface |  | 1.681 | mm | 0.00672 | printed | table 17, with the cover glass left out (its length in air) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K (KA) = 0 for all aspheric surfaces. The table has K = -1.
- The table was read by an AI from the text of the patent and traced before it was taken.
