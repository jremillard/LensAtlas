# Miniature camera lens, 6 elements, 4.32 mm, f/2.47

- lens: US12523849B2/example-1
- source: US12523849B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: near
- focal_length_mm: 4.32
- f_number: 2.47
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 4.32 mm at f/2.47, with a
half field of 33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.21 | 1.52 / 64.2 | element 1 |
| 2 | infinity | 0.265 | 1.55 / 29.9 | element 2 |
| 3 | infinity | 0.02 | 1.53 / 65.4 | element 3, changes its shape |
| 4 | infinity | 0.5014 | air |  |
| 5 | infinity | -0.2587 | air | stop |
| 6 | 1.6201 | 0.6894 | 1.55 / 56.1 | element 4, asphere |
| 7 | -49.5013 | 0.0523 | air | asphere |
| 8 | -54.1298 | 0.2878 | 1.67 / 20.4 | element 5, asphere |
| 9 | 5.2246 | 0.48 | air | asphere |
| 10 | 8.8787 | 0.2897 | 1.67 / 20.4 | element 6, asphere |
| 11 | 5.5049 | 0.1561 | air | asphere |
| 12 | -4.5183 | 0.9823 | 1.55 / 56.1 | element 7, asphere |
| 13 | -2.6031 | 0.4535 | air | asphere |
| 14 | -330.6803 | 0.5099 | 1.55 / 56.1 | element 8, asphere |
| 15 | -13.8248 | 0.0351 | air | asphere |
| 16 | 5.1427 | 0.729 | 1.54 / 55.8 | element 9, asphere |
| 17 | 1.5061 | 0.7464 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.5929 | 1.0296E-02 | -2.4203E-04 | -1.4226E-04 | -2.8771E-05 | -4.204E-06 | -7.9621E-07 | -1.4047E-07 |
| 7 | -90 | -5.5534E-03 | 1.7644E-04 | -7.6308E-04 | 1.8111E-04 | -2.6962E-05 | 8.6179E-06 | 9.9705E-06 |
| 8 | 90 | 1.0319E-02 | 3.528E-03 | -4.2814E-04 | 2.4584E-04 | -3.3894E-05 | -1.1887E-06 | 1.6944E-06 |
| 9 | -36.5869 | 1.8089E-02 | 2.2612E-03 | 9.2393E-06 | 1.4574E-04 | -1.5613E-05 | -2.8036E-06 | -1.1931E-06 |
| 10 | 70.177 | -1.3718E-01 | -2.1811E-03 | -4.0528E-04 | 1.6685E-04 | 1.6111E-05 | -8.621E-06 | -1.1876E-05 |
| 11 | -40.8963 | -1.2537E-01 | 1.3528E-02 | 1.7672E-03 | 6.7892E-04 | 2.2966E-04 | -1.5683E-06 | -4.2877E-05 |
| 12 | -64.1922 | -7.8883E-02 | 1.4772E-02 | -1.6314E-03 | 4.1378E-05 | 2.5336E-04 | 7.3899E-05 | -3.4555E-05 |
| 13 | -7.6668 | -4.8903E-02 | 3.5957E-02 | -1.9871E-02 | -8.9538E-04 | 8.5157E-04 | -2.6132E-04 | -5.9855E-05 |
| 14 | 90 | -1.392E-01 | -9.2185E-03 | 4.1265E-03 | -3.7932E-03 | 1.9884E-03 | -5.3684E-04 | 4.3315E-05 |
| 15 | 19.8743 | 1.1645E-02 | -1.3014E-02 | -3.4175E-03 | -1.1953E-03 | 1.3716E-03 | -1.4832E-03 | 4.325E-04 |
| 16 | -6.1367 | -7.4011E-01 | 2.6516E-01 | -1.0114E-01 | 2.9875E-02 | -1.0111E-02 | 2.905E-03 | -9.5191E-05 |
| 17 | -5.3965 | -9.8969E-01 | 1.5224E-01 | -8.6318E-02 | 1.7272E-02 | -1.3166E-02 | 4.4595E-03 | -4.6653E-04 |

| surface | A18 | A20 |
|---|---|---|
| 6 | 1.8692E-07 | 4.2623E-08 |
| 7 | 6.7136E-06 | 1.6807E-06 |
| 8 | 2.3219E-06 | 7.6846E-07 |
| 9 | 2.7139E-07 | -2.9233E-07 |
| 10 | -2.5638E-06 | -1.473E-06 |
| 11 | -1.3144E-05 | -4.3326E-07 |
| 12 | -1.2093E-05 | 6.8585E-07 |
| 13 | 1.1045E-04 | 5.3485E-05 |
| 14 | -6.3244E-05 | 1.7739E-05 |
| 15 | -1.3907E-04 | 8.4365E-05 |
| 16 | -1.2255E-04 | 1.2168E-04 |
| 17 | 8.4923E-04 | -1.4684E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.1 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 3.01 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Aspheric terms unclear:** the terms are copied as printed, but rays away from the axis do not
  get through the lens with them. The terms probably belong to heights divided by a radius for each
  surface that the patent does not print.
- The indices are printed with two decimals only. The calculated focal length is therefore 4.24 mm,
  not the printed 4.32 mm; with the usual third decimals of these plastics the difference gets
  smaller.
- The first three plates are a focusing unit with a soft layer. The patent prints three states of
  surface 3: plane for an object at 350, radius 3.5 at 150, radius -4.72 at infinity. The plane one
  is given here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
