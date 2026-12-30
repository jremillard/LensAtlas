# Infrared telescope with two fields, 2.0 times

- lens: US5933272A/table-2
- source: US5933272A
- example: Table TWO, in text.md
- type: afocal telescope
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10
- reading: AI

## Description

The wide field, with three more lenses swung in, of an infrared telescope for 8 to 10 um. It makes
an intermediate image, where a device can limit too strong light. By the US Army.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 10 um. The patent names only the materials gallium arsenide
  (GaAs) and zinc sulfide (ZnS); 3.2771 and 2.2005 are the usual values. The printed magnification
  follows with them.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter 38.1.
- Half field: 3.8 degrees.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.9516 | 14.30782 | 3.2771 | GaAs, asphere |
| 2 | 592.4753 | 13.0175 | air |  |
| 3 | -44.49064 | 8.6106 | 3.2771 | GaAs |
| 4 | -60.3631 | 2.3749 | 2.2005 | ZnS |
| 5 | -56.34406 | 49.53254 | air | asphere |
| 6 | 381.3454 | 9.4996 | 3.2771 | GaAs |
| 7 | -1504.544 | 7.24154 | 2.2005 | ZnS |
| 8 | 175.5709 | 20.70608 | air | asphere |
| 9 | 31.57499 | 10.28446 | 3.2771 | GaAs, asphere |
| 10 | 39.97706 | 38.1 | air |  |
| 11 | -20.60448 | 8.37184 | 3.2771 | GaAs |
| 12 | -21.63318 | 0.3937 | air |  |
| 13 | -825.1647 | 8.37438 | 2.2005 | ZnS |
| 14 | 49.54016 | 9.83996 | 3.2771 | GaAs |
| 15 | -785.1767 | 22.86 | air | asphere |
| 16 | infinity | 25.4 | air | aperture stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.490501 | -6.458997E-09 | 1.382531E-13 | -4.471404E-17 | 3.056665E-21 |
| 5 | 0 | -8.268717E-07 | -2.034566E-10 | 4.618219E-13 | -3.801828E-18 |
| 8 | 0 | -1.134224E-07 | 2.928413E-11 | -2.543862E-14 | 9.442555E-18 |
| 9 | 0 | -9.238995E-07 | -7.167802E-10 | -3.578753E-13 | -1.115551E-15 |
| 15 | 0 | 4.204621E-07 | -1.797635E-10 | -3.356082E-12 | 5.888357E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| total_length | distance from surface 1 to the exit pupil |  | 223.515 | mm | 0.05 | printed | Table 5 (OAL) less 0.5 in front of the first lens |
| angular_magnification | angular magnification |  | 1.957 |  | 0.00782848 | printed | Table 5: focal length 3.6696 divided by 1.875 of the ideal lens behind the telescope |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches. Here they are in mm, with the aspheric terms converted too.
- The magnification is negative in the patent: the image is upside down.
- The table prints the radius of surface 4 as "-2.376S" and once more as -2.3765.
- The table was read by an AI from the text of the patent and traced before it was taken.
