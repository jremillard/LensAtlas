# Lithography lens with two concave mirrors, 193 nm, NA 1.3, table 5

- lens: US6995930B2/table-5
- source: US6995930B2
- example: Tables 5 and 6, in text.md
- type: lithography, mirrors and lenses
- elements: 29
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 1.3
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Carl Zeiss, from the patent
"Catadioptric projection objective with geometric beam splitting". Water fills the space between the
last lens and the wafer. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 40 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.325.
- Field: image heights up to 13.29.
- Image: surface 64, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | 280.911554 | 29.101593 | 1.56029525 |  |
| 3 | even asphere | 1315.382634 | 67.564457 | air |  |
| 4 | sphere | 1226.076021 | 36.889857 | 1.56029525 |  |
| 5 | sphere | -224.620142 | 132.650952 | air |  |
| 6 | sphere | 132.55745 | 37.873616 | 1.56029525 |  |
| 7 | even asphere | -1652.923938 | 26.883045 | air |  |
| 8 | sphere | infinity | 138.896699 | air | stop |
| 9 | even asphere | 175.542348 | 36.33374 | 1.56029525 |  |
| 10 | sphere | -236.570865 | 100.002684 | air |  |
| 11 | sphere | infinity | 9.995756 | air |  |
| 12 | sphere | infinity | -81.094895 | mirror | plane mirror |
| 13 | sphere | -208.565918 | -48.990866 | 1.56029525 |  |
| 14 | even asphere | 517.535257 | -178.645431 | air |  |
| 15 | sphere | 398.15664 | -15 | 1.56029525 |  |
| 16 | sphere | -950.11434 | -73.251055 | air |  |
| 17 | sphere | 116.287221 | -15 | 1.56029525 |  |
| 18 | even asphere | 473.502609 | -41.360609 | air |  |
| 19 | sphere | 194.854755 | 41.360609 | mirror | concave mirror |
| 20 | even asphere | 473.502609 | 15 | 1.56029525 |  |
| 21 | sphere | 116.287221 | 73.251055 | air |  |
| 22 | sphere | -950.11434 | 15 | 1.56029525 |  |
| 23 | sphere | 398.15664 | 178.645431 | air |  |
| 24 | even asphere | 517.535257 | 48.990866 | 1.56029525 |  |
| 25 | sphere | -208.565918 | 81.097016 | air |  |
| 26 | sphere | infinity | 84.970261 | air |  |
| 27 | sphere | 176.145326 | 23.179878 | 1.56029525 |  |
| 28 | even asphere | 756.736803 | 0.944155 | air |  |
| 29 | sphere | 314.641675 | 30.039119 | 1.56029525 |  |
| 30 | sphere | -500.071834 | 218.12639 | air |  |
| 31 | sphere | -108.65146 | 15 | 1.56029525 |  |
| 32 | even asphere | -785.250977 | 30.057005 | air |  |
| 33 | sphere | -182.598151 | -30.057005 | mirror | concave mirror |
| 34 | even asphere | -785.250977 | -15 | 1.56029525 |  |
| 35 | sphere | -108.65146 | -218.12639 | air |  |
| 36 | sphere | -500.071834 | -30.039119 | 1.56029525 |  |
| 37 | sphere | 314.641675 | -0.944155 | air |  |
| 38 | even asphere | 756.736803 | -23.179878 | 1.56029525 |  |
| 39 | sphere | 176.145326 | -49.965147 | air |  |
| 40 | sphere | infinity | -10.012234 | air |  |
| 41 | sphere | infinity | 69.993842 | mirror | plane mirror |
| 42 | sphere | -340.701792 | 14.476713 | 1.56029525 |  |
| 43 | sphere | -198.092016 | 38.433493 | air |  |
| 44 | sphere | -681.785807 | 14.078463 | 1.56029525 |  |
| 45 | sphere | -317.005432 | 27.751722 | air |  |
| 46 | sphere | -110.357531 | 9.500172 | 1.56029525 |  |
| 47 | sphere | 311.0651 | 22.41499 | air |  |
| 48 | even asphere | -1344.254472 | 43.792412 | 1.56029525 |  |
| 49 | sphere | -138.390126 | 5.810077 | air |  |
| 50 | sphere | 552.864897 | 42.476541 | 1.56029525 |  |
| 51 | sphere | -483.961511 | 63.87564 | air |  |
| 52 | even asphere | 1021.980459 | 38.430027 | 1.56029525 |  |
| 53 | sphere | -410.501933 | 0.936239 | air |  |
| 54 | sphere | 578.82223 | 39.856519 | 1.56029525 |  |
| 55 | sphere | -723.060175 | 0.932875 | air |  |
| 56 | sphere | 283.549462 | 33.604225 | 1.56029525 |  |
| 57 | even asphere | 1607.080204 | 0.891917 | air |  |
| 58 | sphere | 167.944629 | 33.588386 | 1.56029525 |  |
| 59 | sphere | 370.375071 | 0.941416 | air |  |
| 60 | sphere | 94.822236 | 39.056245 | 1.56029525 |  |
| 61 | sphere | 175.331402 | 0.94486 | air |  |
| 62 | sphere | 58.889747 | 49.845949 | 1.56029525 |  |
| 63 | sphere | infinity | 2 | 1.4368226 | water |
| 64 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.886968E-08 | 1.135834E-12 | 2.52644E-17 | -2.060922E-21 | -7.650561E-25 | 5.723867E-29 |
| 7 | 0 | 6.178555E-08 | 6.960497E-13 | -5.947244E-17 | 3.751921E-20 | -4.325897E-24 | 7.686244E-29 |
| 9 | 0 | -1.273482E-07 | 4.93821E-12 | -3.380917E-16 | 1.794088E-20 | -7.057449E-25 | 2.539541E-30 |
| 14 | 0 | -2.178828E-08 | -2.747119E-13 | 2.007136E-17 | 1.731842E-21 | -2.027055E-25 | 5.42364E-30 |
| 18 | 0 | 1.372393E-08 | -3.413863E-13 | 1.076781E-17 | -3.258468E-22 | 6.466061E-27 | -5.896986E-32 |
| 20 | 0 | 1.372393E-08 | -3.413863E-13 | 1.076781E-17 | -3.258468E-22 | 6.466061E-27 | -5.896986E-32 |
| 24 | 0 | -2.178828E-08 | -2.747119E-13 | 2.007136E-17 | 1.731842E-21 | -2.027055E-25 | 5.42364E-30 |
| 28 | 0 | 7.190084E-08 | -5.639061E-13 | 9.086478E-18 | 8.555051E-22 | -2.763206E-26 | -9.351012E-31 |
| 32 | 0 | -3.011106E-08 | 1.342687E-12 | -6.959794E-17 | 3.712216E-21 | -1.392566E-25 | 2.691744E-30 |
| 34 | 0 | -3.011106E-08 | 1.342687E-12 | -6.959794E-17 | 3.712216E-21 | -1.392566E-25 | 2.691744E-30 |
| 38 | 0 | 7.190084E-08 | -5.639061E-13 | 9.086478E-18 | 8.555051E-22 | -2.763206E-26 | -9.351012E-31 |
| 48 | 0 | -5.757903E-08 | 1.903176E-12 | -7.267601E-17 | 1.940815E-21 | -1.899677E-25 | -4.747025E-30 |
| 52 | 0 | -3.792122E-08 | 1.535276E-12 | -1.992532E-17 | -4.676144E-22 | 2.069154E-26 | -2.314945E-31 |
| 57 | 0 | -2.413143E-08 | 2.795676E-12 | -1.365078E-16 | 5.749863E-21 | -1.655627E-25 | 2.725293E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 1.3. The one at the object is
  calculated with the magnification.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Field: "a full field of 265.5 mm^2" is printed, meant is 26 mm x 5.5 mm as in the first
  embodiment.
- Stop: the text puts it in the first part of lenses. Surface 8 is the plane without glass there.
- With NA 1.3 the path difference on the axis is 0.014 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
