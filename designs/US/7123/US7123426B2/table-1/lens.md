# Very wide-angle projection lens, 11 lenses, f = 8.8 mm, F/3, half field 55 degrees

- lens: US7123426B2/table-1
- source: US7123426B2
- example: table 1 with tables 2 and 3, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.806583
- f_number: 3
- half_field_deg: 55
- wavelength_um: 0.55
- reading: AI

## Description

A lens for a thin rear projection television, by 3M. It throws the picture over a full angle of 110
degrees, so the cabinet can be very flat. The first lens pair is strongly negative, with one plastic
lens with an aspheric surface. The table runs from the screen to the light modulator.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.55 um, the main wavelength of Table 2. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 755 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.7004 | 3 | 1.62261 / 60.3 | SK16 |
| 2 | 25.176 | 0.05 | air |  |
| 3 | 25.176 | 4 | 1.49296 / 57.2 | plastic |
| 4 | 11.09472 | 35.68789 | air | asphere |
| 5 | 74.447 | 1.866667 | 1.77582 / 49.6 | N-LAF34 |
| 6 | 9.0968 | 7.2 | 1.62366 / 36.4 | F2 |
| 7 | -12.5675 | 2 | 1.77582 / 49.6 | N-LAF34 |
| 8 | -46.676 | 6.775973 | air | aperture stop |
| 9 | -80.8308 | 2.333333 | 1.71583 / 53.8 | N-LAK8 |
| 10 | 85.79379 | 1.491645 | air |  |
| 11 | -67.755 | 5.352434 | 1.49830 / 81.6 | N-PK52 |
| 12 | -18.0787 | 0.1866667 | air |  |
| 13 | 56.217 | 9.481976 | 1.49830 / 81.6 | N-PK52 |
| 14 | -27.3991 | 0.1866667 | air |  |
| 15 | 91.167 | 2.4 | 1.81185 / 25.4 | PBH6 |
| 16 | 20.5695 | 11.47223 | 1.49830 / 81.6 | N-PK52 |
| 17 | -115.465 | 0.1866667 | air |  |
| 18 | 32 | 5.992456 | 1.49830 / 81.6 | N-PK52 |
| 19 | 231.217 | 2.692432 | air |  |
| 20 | infinity | 23.4 | 1.51852 / 64.2 | BK7 |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 3 | 1.48897 / 70.4 | FK5 |
| 23 | infinity | 0.48 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.8938386 | 1.99E-05 | -7.468E-08 | 3.523E-10 | -5.97E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.806583 | mm | 0.0352 | printed | Table 2 in text.md |
| magnification | magnification |  | -0.01134926 |  | 4.54e-05 | printed | Table 2 in text.md |
| bfl | paraxial focus from the last surface, object at infinity |  | 0.4613371 | mm | 0.004 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses. Their indices come from the formulas of the makers in the
  refractiveindex.info data. For the old names BK7, FK5 and N-PK52 the formulas of N-BK7, N-FK5 and
  N-PK52A are used. The plastic is printed as 1.491 / 57.2 at the d line; at 0.55 um this gives
  1.49296. With these values the focal length and the focus agree with the printed seven digits
  within 0.001 mm.
- The more exact values of Table 3 are used. Table 1 has the same lens with rounded curvatures.
- The text prints A4 of surface 4 as "1.99e5". It means 1.99e-5: only then do the rays meet.
- The text gives F/2.8 in one place, the program output in Table 2 F/3. F/3 is used.
- Two flat blocks at the end stand for the prism and the cover of the light modulator.
- The table was read by an AI from the text of the patent and traced before it was taken.
