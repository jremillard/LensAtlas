# Lithography lens for 365 nm, NA 0.3, 1/2.5, embodiment 2

- lens: US6084723A/embodiment-2
- source: US6084723A
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.4
- numerical_aperture: 0.3
- wavelength_um: 0.365
- reading: AI

## Description

A reduction lens for steppers with the i line of mercury (365 nm) and a large image field, by Nikon,
from the patent "Exposure apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 365 nm, the wavelength of the lens.

## System

- Object at a distance of 70.95 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.12.
- Field: image heights up to 25.95.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 438.9848 | 29.298 | 1.61536 |  |
| 2 | -245.039 | 8.217 | air |  |
| 3 | -166.0688 | 19.157 | 1.61298 |  |
| 4 | 376.2596 | 6.534 | air |  |
| 5 | 785.8269 | 24.879 | 1.61536 |  |
| 6 | -272.5224 | 0.833 | air |  |
| 7 | 275.3049 | 30.833 | 1.61536 |  |
| 8 | -347.8966 | 0.833 | air |  |
| 9 | 257.325 | 15.417 | 1.61536 |  |
| 10 | 123.5907 | 21.196 | air |  |
| 11 | 571.2622 | 25 | 1.48734 |  |
| 12 | -968.7476 | 0.833 | air |  |
| 13 | 154.2173 | 14.583 | 1.61536 |  |
| 14 | 100.9802 | 27.566 | air |  |
| 15 | -188.6211 | 14.583 | 1.61536 |  |
| 16 | 265.1972 | 61.127 | air |  |
| 17 | -116.3706 | 15.417 | 1.61298 |  |
| 18 | -265.4487 | 7.179 | air |  |
| 19 | -179.9332 | 24.447 | 1.48734 |  |
| 20 | -149.1401 | 0.833 | air |  |
| 21 | -369.4268 | 17.894 | 1.61536 |  |
| 22 | -192.0942 | 0.833 | air |  |
| 23 | -904.4969 | 19.479 | 1.48734 |  |
| 24 | -242.2845 | 0.833 | air |  |
| 25 | 226.8559 | 26.591 | 1.61536 |  |
| 26 | -1048.27 | 0.833 | air |  |
| 27 | 216.9626 | 21.096 | 1.61536 |  |
| 28 | 766.488 | 0.833 | air |  |
| 29 | 165.7666 | 20.473 | 1.61536 |  |
| 30 | 383.2054 | 5.876 | air |  |
| 31 | 956.6166 | 27.675 | 1.61536 |  |
| 32 | 87.2387 | 18.2 | air |  |
| 33 | -201.4157 | 12.5 | 1.61298 |  |
| 34 | 213.6915 | 13.98 | air |  |
| 35 | infinity | 22.494 | air | stop |
| 36 | -138.4657 | 12.5 | 1.61298 |  |
| 37 | -2357.25 | 8.609 | air |  |
| 38 | -241.524 | 17.723 | 1.61536 |  |
| 39 | -204.8462 | 1.448 | air |  |
| 40 | -1852.25 | 22.824 | 1.61536 |  |
| 41 | -174.0053 | 0.833 | air |  |
| 42 | 268.5612 | 28.273 | 1.48734 |  |
| 43 | -355.5957 | 0.833 | air |  |
| 44 | 332.4732 | 22.101 | 1.61536 |  |
| 45 | -701.863 | 9.127 | air |  |
| 46 | -273.724 | 18.333 | 1.61298 |  |
| 47 | 155.0581 | 3.328 | air |  |
| 48 | 161.9132 | 29.479 | 1.61536 |  |
| 49 | -1617.27 | 0.833 | air |  |
| 50 | 188.0944 | 29.979 | 1.48734 |  |
| 51 | -532.8834 | 87.293 | air |  |
| 52 | -1061.89 | 17.9 | 1.61536 |  |
| 53 | -186.0014 | 4.601 | air |  |
| 54 | -126.4247 | 12.5 | 1.61536 |  |
| 55 | 102.5376 | 0.833 | air |  |
| 56 | 73.4643 | 17.917 | 1.61536 |  |
| 57 | 1587.7 | 23.416 | air |  |

The number in the material column is the index at 365 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.4 |  | 0.0016 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.3. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 51.9 mm.
- Stop: the text puts it in the air gap after surface 34, without a distance. The table here has it
  13.98 mm behind that surface. This is calculated: there the chief ray of the edge of the field
  meets the axis, if it leaves parallel to the axis at the image.
- With NA 0.3 the path difference on the axis is 0.013 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
