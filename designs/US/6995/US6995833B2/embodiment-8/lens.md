# Catadioptric lithography lens 1:6 NA 1.3, water immersion, 193 nm

- lens: US6995833B2/embodiment-8
- source: US6995833B2
- example: embodiment 8, tables 15 and 16 in text.md
- type: lithography, mirrors and lenses
- elements: 29
- surfaces: sphere, even asphere, mirror
- materials: fused silica and calcium fluoride, water
- configurations: 1
- object: finite
- magnification: -0.166667
- numerical_aperture: 1.3
- wavelength_um: 0.193
- reading: AI

## Description

A lens for a chip-making machine (stepper) that prints the pattern of a mask on a silicon wafer, 6
times smaller, by Canon. Lenses make a first intermediate image, a concave mirror with a few lenses
in front of it a second one, and a last lens group the final image. Two flat mirrors fold the light.
The field lies beside the axis. Water fills the gap between the last lens and the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.0 nm, as printed: SiO2 1.5609, CaF2 1.5018, water 1.437.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 145.94546 from surface 1.
- Stop: surface 52.
- Numerical aperture at the object 0.216667.
- Field: image heights up to 13.75.
- Image: surface 61, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -154.287 | 15 | SiO2 |  |
| 2 | sphere | -196.67456 | 1 | air |  |
| 3 | sphere | 271.02074 | 30.66734 | SiO2 |  |
| 4 | even asphere | 3307.51664 | 1 | air |  |
| 5 | sphere | 413.33733 | 52.665 | SiO2 |  |
| 6 | sphere | -494.51307 | 1 | air |  |
| 7 | sphere | 195.58448 | 41.17963 | SiO2 |  |
| 8 | sphere | 596.5589 | 1 | air |  |
| 9 | sphere | 255.65356 | 27.18086 | SiO2 |  |
| 10 | sphere | 779.93188 | 125.52779 | air |  |
| 11 | sphere | -279.35189 | 15 | SiO2 |  |
| 12 | sphere | -519.58501 | 42.92339 | air |  |
| 13 | sphere | -85.40352 | 53.38301 | SiO2 |  |
| 14 | sphere | -99.37546 | 1 | air |  |
| 15 | sphere | -448.36094 | 36.61211 | SiO2 |  |
| 16 | sphere | -164.25892 | 1 | air |  |
| 17 | sphere | 2393.93825 | 26.68106 | SiO2 |  |
| 18 | sphere | -397.60573 | 1 | air |  |
| 19 | even asphere | 227.34498 | 36.35167 | SiO2 |  |
| 20 | sphere | -1683.66137 | 373.74735 | air |  |
| 21 | sphere | -143.15737 | 19.5357 | SiO2 |  |
| 22 | sphere | -1119.01014 | 27.5511 | air |  |
| 23 | even asphere | -146.62325 | 21.17304 | SiO2 |  |
| 24 | sphere | -472.87721 | 28.24428 | air |  |
| 25 | sphere | -177.44307 | -28.24428 | mirror | concave mirror |
| 26 | sphere | -472.87721 | -21.17304 | SiO2 |  |
| 27 | even asphere | -146.62325 | -27.5511 | air |  |
| 28 | sphere | -1119.01014 | -19.5357 | SiO2 |  |
| 29 | sphere | -143.15737 | -274.51119 | air |  |
| 30 | sphere | infinity | 175.55596 | mirror | folding mirror |
| 31 | sphere | -1007.86975 | 22.51471 | SiO2 |  |
| 32 | sphere | -350.68784 | 1.31349 | air |  |
| 33 | sphere | 2593.33387 | 23.65495 | SiO2 |  |
| 34 | sphere | -731.02692 | 15.16668 | air |  |
| 35 | sphere | 567.38767 | 23.7542 | SiO2 |  |
| 36 | sphere | 23428.27016 | 245.78935 | air |  |
| 37 | sphere | infinity | -135.18935 | mirror | folding mirror |
| 38 | sphere | -237.46337 | -48.9427 | SiO2 |  |
| 39 | sphere | -345.85731 | -111.6504 | air |  |
| 40 | sphere | 417.56614 | -16.35639 | SiO2 |  |
| 41 | even asphere | -219.30461 | -104.37575 | air |  |
| 42 | sphere | -290.48971 | -22.94275 | SiO2 |  |
| 43 | sphere | -386.22049 | -42.36333 | air |  |
| 44 | sphere | -335.82829 | -45.51854 | SiO2 |  |
| 45 | sphere | -1059.6387 | -5.0024 | air |  |
| 46 | even asphere | -267.22081 | -63.25321 | SiO2 |  |
| 47 | sphere | 14661.61326 | -62.02904 | air |  |
| 48 | sphere | 285.1662 | -23.32677 | SiO2 |  |
| 49 | sphere | 651.16397 | -1 | air |  |
| 50 | even asphere | -280.63451 | -37.42811 | SiO2 |  |
| 51 | sphere | -2186.11909 | -10.40784 | air |  |
| 52 | sphere | infinity | -1 | air | aperture stop |
| 53 | sphere | -288.2153 | -68.22077 | SiO2 |  |
| 54 | sphere | 5967.10424 | -1 | air |  |
| 55 | even asphere | -186.83016 | -57.59271 | SiO2 |  |
| 56 | sphere | -1369.28288 | -1 | air |  |
| 57 | sphere | -90.93232 | -41.79047 | SiO2 |  |
| 58 | even asphere | -175.53158 | -1.62165 | air |  |
| 59 | sphere | -85.37446 | -46.16012 | CaF2 |  |
| 60 | sphere | infinity | -1.23285 | water |  |
| 61 | sphere | infinity |  |  | image |

Materials: the indices are SiO2 1.5609, CaF2 1.5018, water 1.437 at 193.0 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 129.5067 | 3.297417E-08 | 5.500704E-14 | 6.229347E-19 | -8.172163E-23 | 1.08456E-27 | 1.203985E-32 | -3.711867E-37 |
| 19 | 1.102358 | -2.108264E-08 | -4.785323E-13 | -1.257926E-17 | -1.258379E-22 | -4.061811E-26 | 2.042733E-30 | -9.262486E-35 |
| 23 | -0.05735946 | 3.096093E-08 | 1.359473E-12 | 5.79089E-17 | 1.064632E-21 | -1.427878E-26 | -9.529667E-30 | 1.28966E-33 |
| 27 | -0.05735946 | 3.096093E-08 | 1.359473E-12 | 5.79089E-17 | 1.064632E-21 | -1.427878E-26 | -9.529667E-30 | 1.28966E-33 |
| 41 | 0.1491604 | -3.99872E-09 | 1.165315E-13 | -4.222672E-18 | 6.52521E-22 | -2.932342E-26 | 2.234264E-31 | 1.397471E-35 |
| 46 | -0.6748458 | 3.981173E-09 | 8.065036E-14 | -4.459159E-19 | 3.297952E-23 | -5.241931E-29 | 3.252312E-34 | 1.200981E-37 |
| 50 | -0.8293088 | 2.629535E-08 | -2.446508E-14 | -1.516995E-18 | -3.173867E-22 | 1.131857E-26 | -1.516431E-31 | 7.642264E-37 |
| 55 | -0.1646877 | 8.027696E-09 | -5.338898E-13 | -6.351902E-19 | 1.440657E-21 | -4.741168E-26 | 1.648924E-30 | -2.164446E-35 |
| 58 | 1.11529 | -2.683821E-08 | -7.764043E-12 | 1.332891E-15 | -2.073183E-19 | 2.737199E-23 | -1.861469E-27 | 5.739376E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.166667 |  | 0.000667 | printed | table 15 in text.md |
| bf | paraxial image from the last surface of the table |  | -1.23285 | mm | 0.004 | printed | table 16 in text.md |

## Printed but not compared

- Distance from object to image in the folded machine L = 1704.76 mm, and the powers and ratios
  above the table.
- The curves of the lateral aberrations.

## Notes

- The path difference on the axis stays below a tenth of a wave at the full aperture. One wrong
  digit would give hundreds of waves, so the whole table is right.
- The two folding mirrors (FM1 and FM2) stand at 45 degrees in the machine. As in the patent, they
  are flat mirrors on one straight axis here.
- Surfaces next to the concave mirror appear twice, because the light passes these lenses on the way
  there and back.
- The printed field at the wafer lies between 2.75 and 13.75 mm from the axis, a rectangle of at
  least 17 x 8 mm.
- US7053986B2 has the same tables, but its text lost half of the aspheric terms.
- The patent prints the numerical aperture at the wafer, 1.3. At the reticle it is 6 times smaller.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the patent gives the numerical aperture at the image, 1.3. At the object it is
  smaller by the magnification.
