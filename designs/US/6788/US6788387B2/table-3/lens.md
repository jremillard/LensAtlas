# Lithography lens for 248 nm, NA 0.8, table 3

- lens: US6788387B2/table-3
- source: US6788387B2
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 51
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.248238
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Zeiss, from
the patent "Lithographic objective having a first lens group including only lenses having a positive
refractive power".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.2 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32.75 from surface 1, in a medium 0.99998200.
- Stop: surface 36.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 480.223886444 | 16.335451604 | 1.50839641 | asphere |
| 2 | -1314.056977504 | 2.406701682 | 0.99998200 |  |
| 3 | 329.047567482 | 20.084334424 | 1.50839641 |  |
| 4 | -305.091682732 | 4.977873027 | 0.99998200 |  |
| 5 | 383.800850809 | 34.498893572 | 1.50839641 | asphere |
| 6 | 132.468446407 | 27.572735356 | 0.99998200 |  |
| 7 | -146.238861297 | 7 | 1.50839641 |  |
| 8 | 202.067070373 | 26.902804948 | 0.99998200 |  |
| 9 | -124.60415239 | 7 | 1.50839641 |  |
| 10 | -9484.579900199 | 32.328722869 | 0.99998200 |  |
| 11 | -199.920035154 | 13.239699068 | 1.50839641 |  |
| 12 | -156.061108055 | 0.750000376 | 0.99998200 |  |
| 13 | -647.599685325 | 32.765465982 | 1.50839641 |  |
| 14 | -169.327287667 | 0.75 | 0.99998200 |  |
| 15 | 54987.154632328 | 43.791248851 | 1.50839641 |  |
| 16 | -198.179168899 | 0.75 | 0.99998200 |  |
| 17 | 179.965671297 | 37.961498762 | 1.50839641 |  |
| 18 | 730.008903751 | 0.75 | 0.99998200 |  |
| 19 | 155.80215006 | 40.190627192 | 1.50839641 |  |
| 20 | 525.570694901 | 3.398727679 | 0.99998200 | asphere |
| 21 | 210.625893853 | 10.671567855 | 1.50839641 |  |
| 22 | 118.365024068 | 39.388505884 | 0.99998200 |  |
| 23 | -290.993996128 | 7 | 1.50839641 |  |
| 24 | 153.643732808 | 24.440280468 | 0.99998200 |  |
| 25 | -364.763623225 | 7 | 1.50839641 |  |
| 26 | 201.419421908 | 40.566258495 | 0.99998200 |  |
| 27 | -109.336657265 | 7 | 1.50839641 |  |
| 28 | 1061.293067334 | 13.765515688 | 0.99998200 |  |
| 29 | -569.739152405 | 43.187833722 | 1.50839641 |  |
| 30 | -187.461049756 | 0.75 | 0.99998200 |  |
| 31 | 1880.153525684 | 40.009394091 | 1.50839641 |  |
| 32 | -286.975850149 | 0.75 | 0.99998200 |  |
| 33 | 1960.53535423 | 35.788625356 | 1.50839641 |  |
| 34 | -378.322213808 | 11.7059 | 0.99998200 |  |
| 35 | infinity | -4.1059 | 0.99998200 |  |
| 36 | 665.988216308 | 27.299895961 | 1.50839641 | stop |
| 37 | -1514.956732781 | 0.75 | 0.99998200 |  |
| 38 | 392.166724592 | 35.529695156 | 1.50839641 |  |
| 39 | -2215.367253951 | 37.377386813 | 0.99998200 |  |
| 40 | -235.632993037 | 38.989537996 | 1.50839641 |  |
| 41 | -252.020337993 | 0.835229633 | 0.99998200 |  |
| 42 | 269.631401556 | 32.688617719 | 1.50839641 |  |
| 43 | 1450.501345093 | 0.750000001 | 0.99998200 |  |
| 44 | 138.077824305 | 29.652384517 | 1.50839641 |  |
| 45 | 255.416969175 | 2.589243681 | 0.99998200 |  |
| 46 | 139.090220366 | 30.752909421 | 1.50839641 |  |
| 47 | 560.532964454 | 8.142484947 | 0.99998200 |  |
| 48 | infinity | 73.619847203 | 1.50839641 |  |
| 49 | infinity | 0.9 | 0.99998200 |  |
| 50 | infinity | 4 | 1.50839641 |  |
| 51 | infinity | 12 | 0.99998200 |  |

The number in the material column is the index at 248.2 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.53339646E-08 | -3.34404782E-12 | 1.96004118E-16 | 8.21742864E-21 | -5.28631864E-24 | 4.96925973E-28 |
| 5 | 0 | 2.89631842E-08 | 7.7423759E-13 | -2.72916513E-16 | -8.20523716E-21 | 4.42916563E-24 | -5.10235191E-28 |
| 20 | 0 | 1.99502967E-08 | -7.64732709E-13 | 3.50640997E-18 | -2.76255251E-22 | -3.64439666E-26 | 5.10177997E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Field: a slit of 8 x 26 mm at the image.
- Stop: the printed diaphragm lies at the front of this lens.
- Gas: the table gives the gas between the lenses with its own index, a little below 1.
- With NA 0.8 the path difference on the axis is 0.014 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: A14 of surface 5 is printed as -5.10235191E-025. With E-28 the blur at the
  edge of the field is 0.06 um, as printed 756 um.
