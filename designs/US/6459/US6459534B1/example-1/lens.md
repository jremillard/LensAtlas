# Lithography lens for 193 nm, NA 0.65, example 1

- lens: US6459534B1/example-1
- source: US6459534B1
- example: Numerical example 1, in text.md
- type: lithography, lenses
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Canon, from the patent
"Projection optical system and projection exposure apparatus with the same, and device manufacturing
method". All lenses are quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70 from surface 1.
- Stop: surface 23.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11 | 1.56020 |  |
| 2 | 241.465 | 56.884 | air | asphere |
| 3 | 267.828 | 25.258 | 1.56020 |  |
| 4 | -2696.927 | 22.315 | air |  |
| 5 | 355.072 | 19.305 | 1.56020 | asphere |
| 6 | infinity | 1.048 | air |  |
| 7 | 154.997 | 29.861 | 1.56020 |  |
| 8 | 982.874 | 18.031 | air |  |
| 9 | 166.757 | 21.426 | 1.56020 |  |
| 10 | 237.897 | 43.147 | air |  |
| 11 | -132.031 | 11 | 1.56020 | asphere |
| 12 | infinity | 13.161 | air |  |
| 13 | -127.448 | 11 | 1.56020 |  |
| 14 | 112.752 | 30.387 | air |  |
| 15 | -130.28 | 14.551 | 1.56020 | asphere |
| 16 | infinity | 16.1 | air |  |
| 17 | 2738.653 | 17.304 | 1.56020 |  |
| 18 | -355.68 | 57.482 | air |  |
| 19 | 628.158 | 35.237 | 1.56020 |  |
| 20 | -279.154 | 5.005 | air | asphere |
| 21 | 767.583 | 21.509 | 1.56020 |  |
| 22 | -814.76 | 78.543 | air |  |
| 23 | infinity | 129.473 | air | stop |
| 24 | 401.982 | 22.13 | 1.56020 | asphere |
| 25 | infinity | 1.647 | air |  |
| 26 | 231.031 | 37.985 | 1.56020 |  |
| 27 | 2335.067 | 2.206 | air |  |
| 28 | 216.165 | 29.443 | 1.56020 | asphere |
| 29 | 616.097 | 3.999 | air |  |
| 30 | 142.25 | 41.935 | 1.56020 |  |
| 31 | 441.153 | 12.344 | air |  |
| 32 | infinity | 13.525 | 1.56020 |  |
| 33 | 174.747 | 6.283 | air | asphere |
| 34 | 369.487 | 33.703 | 1.56020 | asphere |
| 35 | infinity | 35.773 | air |  |

The number in the material column is the index at 193.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.169489E-07 | 5.521468E-12 | -1.313218E-16 | 1.023595E-20 | -1.793948E-26 |
| 5 | 0 | 7.740697E-09 | 1.228082E-12 | 1.550282E-17 | -6.688531E-22 | -4.046791E-26 |
| 11 | 0 | -6.762574E-08 | 1.295253E-11 | 1.273198E-15 | -1.120656E-19 | 1.475317E-23 |
| 15 | 0 | -5.70461E-08 | -1.735874E-12 | 3.590224E-16 | -3.791498E-20 | 4.26875E-23 |
| 20 | 0 | 1.749556E-08 | 2.878338E-13 | -1.238659E-19 | -1.863774E-22 | 1.950744E-27 |
| 24 | 0 | -1.202552E-08 | -1.84567E-13 | 7.92657E-18 | -1.467677E-22 | 1.190929E-27 |
| 28 | 0 | 4.480818E-09 | 1.806535E-13 | -1.700337E-17 | -1.029084E-22 | -1.669734E-26 |
| 33 | 0 | 1.562171E-09 | 2.601211E-12 | -8.16548E-16 | -7.681084E-20 | -3.567106E-23 |
| 34 | 0 | 8.993015E-09 | 1.089272E-11 | -1.33043E-15 | -7.492539E-20 | -1.577428E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 27.3 mm.
- Last thickness: from the printed distance of 1000 mm between mask and wafer.
- With NA 0.65 the path difference on the axis is 0.013 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
