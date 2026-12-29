# Catadioptric lithography lens for 157 nm, NA 0.8

- lens: US6717746B2/table-1
- source: US6717746B2
- example: Tables 1 and 2, FIG. 1, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.8
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 157 nm, by Carl Zeiss Semiconductor
Manufacturing Technologies, from the patent "Catadioptric reduction lens". The light goes through a
few lenses to a concave mirror and back, makes a picture in between and is then focused on the
wafer. All lenses are of calcium fluoride. The lenses next to the mirror are passed twice, so they
have a row for each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index of calcium fluoride at about 157 nm, the only wavelength of
  the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 36 from surface 1.
- Stop: surface 36.
- Numerical aperture at the object 0.16.
- Field: not given.
- Image: surface 49, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | 303.9247 | 22.169 | 1.55841 |  |
| 3 | sphere | 2732.7256 | 96.271 | air |  |
| 4 | sphere | infinity | 0 | mirror | folding mirror, drawn straight |
| 5 | sphere | infinity | -468.173 | air |  |
| 6 | sphere | 199.708 | -10.268 | 1.55841 |  |
| 7 | even asphere | 485.9116 | -25.206 | air |  |
| 8 | sphere | 186.813 | -10.064 | 1.55841 |  |
| 9 | sphere | 448.8758 | -19.609 | air |  |
| 10 | sphere | 243.746 | 19.609 | mirror | concave mirror |
| 11 | sphere | 448.8758 | 10.064 | 1.55841 |  |
| 12 | sphere | 186.813 | 25.206 | air |  |
| 13 | even asphere | 485.9116 | 10.268 | 1.55841 |  |
| 14 | sphere | 199.708 | 469.45 | air |  |
| 15 | sphere | infinity | 0 | mirror | folding mirror, drawn straight |
| 16 | sphere | infinity | -100.166 | air |  |
| 17 | sphere | -532.826 | -25.379 | 1.55841 |  |
| 18 | sphere | 635.9179 | -10 | air |  |
| 19 | sphere | infinity | -115.933 | air |  |
| 20 | even asphere | -311.6936 | -24.721 | 1.55841 |  |
| 21 | sphere | -729.4902 | -219.394 | air |  |
| 22 | even asphere | -276.246 | -15.427 | 1.55841 |  |
| 23 | sphere | -448.8506 | -75.934 | air |  |
| 24 | sphere | -158.381 | -30.587 | 1.55841 |  |
| 25 | sphere | -163.4782 | -40.576 | air |  |
| 26 | sphere | 419.7809 | -20.54 | 1.55841 |  |
| 27 | sphere | -237.0092 | -32.234 | air |  |
| 28 | sphere | -428.0516 | -30.182 | 1.55841 |  |
| 29 | even asphere | 693.39 | -23.874 | air |  |
| 30 | even asphere | -241.2068 | -10 | 1.55841 |  |
| 31 | sphere | -182.4638 | -25.712 | air |  |
| 32 | sphere | -422.9386 | -36.706 | 1.55841 |  |
| 33 | sphere | 327.0334 | -7.823 | air |  |
| 34 | sphere | -150.5655 | -28.311 | 1.55841 |  |
| 35 | even asphere | -314.2186 | -15.947 | air |  |
| 36 | sphere | infinity | -3.484 | air | stop |
| 37 | sphere | -172.8501 | -12.272 | 1.55841 |  |
| 38 | sphere | -116.0764 | -25.993 | air |  |
| 39 | even asphere | -230.6308 | -32.436 | 1.55841 |  |
| 40 | sphere | 465.5346 | -4.28 | air |  |
| 41 | sphere | -153.0332 | -30.802 | 1.55841 |  |
| 42 | sphere | -514.5406 | -8.487 | air |  |
| 43 | sphere | -157.6109 | -41.061 | 1.55841 |  |
| 44 | sphere | 2904.8207 | -4.477 | air |  |
| 45 | even asphere | -226.8988 | -24.123 | 1.55841 |  |
| 46 | sphere | 847.7062 | -0.972 | air |  |
| 47 | sphere | infinity | -10 | 1.55841 |  |
| 48 | sphere | infinity | -8.006 | air |  |
| 49 | sphere | infinity |  |  | image |

The number in the material column is the index at 157 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | 3.8786E-09 | -1.577E-13 | 1.627E-17 | -1.1233E-21 | -1.5136E-26 | 8.5713E-31 |
| 13 | 0 | 3.8786E-09 | -1.577E-13 | 1.627E-17 | -1.1233E-21 | -1.5136E-26 | 8.5713E-31 |
| 20 | 0 | 3.6292E-09 | 6.756E-14 | 5.6841E-19 | -6.7883E-23 | 6.7834E-27 | -2.053E-31 |
| 22 | 0 | 1.1976E-08 | 7.3544E-14 | 7.0329E-19 | -1.2632E-23 | -3.0105E-27 | 2.0874E-31 |
| 29 | 0 | -8.3929E-09 | -3.3961E-13 | 8.7632E-18 | -1.4358E-21 | 5.5923E-26 | 2.0181E-30 |
| 30 | 0 | 1.7409E-08 | -1.6961E-13 | 1.1828E-17 | -3.0819E-21 | 1.7008E-25 | -1.6848E-30 |
| 35 | 0 | -2.1445E-08 | 6.7395E-13 | -4.8468E-17 | 5.9926E-21 | -2.8763E-25 | 3.9059E-31 |
| 39 | 0 | 1.6042E-08 | 4.7884E-15 | 2.0832E-16 | -2.8771E-20 | 1.7749E-24 | -1.935E-29 |
| 45 | 0 | -6.5639E-08 | -8.2521E-12 | -1.2733E-16 | -1.1662E-20 | -1.5813E-23 | 6.3953E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that the stop is in front of a negative meniscus lens whose concave side
  faces the image. Surface 36, the plane row in front of that lens, is taken for it.
- Field: the patent gives 22 mm x 7 mm on the wafer, outside the axis, and not where it lies.
- Magnification: not printed. It follows from the table, 5 times smaller. The numerical aperture at
  the object is calculated with it.
- With NA 0.8 the light on the axis meets in one point within less than a tenth of a wavelength, so
  the table is right.
- The patent turns the light with flat mirrors. Its table is drawn straight, without the angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
