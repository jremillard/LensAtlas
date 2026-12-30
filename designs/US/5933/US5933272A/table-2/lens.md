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
- Entrance pupil diameter 1.5.
- Half field: 3.8 degrees.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.65951 | 0.5633 | 3.2771 | GaAs, asphere |
| 2 | 23.3258 | 0.5125 | air |  |
| 3 | -1.7516 | 0.339 | 3.2771 | GaAs |
| 4 | -2.3765 | 0.0935 | 2.2005 | ZnS |
| 5 | -2.21827 | 1.9501 | air | asphere |
| 6 | 15.0136 | 0.374 | 3.2771 | GaAs |
| 7 | -59.234 | 0.2851 | 2.2005 | ZnS |
| 8 | 6.91224 | 0.8152 | air | asphere |
| 9 | 1.24311 | 0.4049 | 3.2771 | GaAs, asphere |
| 10 | 1.5739 | 1.5 | air |  |
| 11 | -0.8112 | 0.3296 | 3.2771 | GaAs |
| 12 | -0.8517 | 0.0155 | air |  |
| 13 | -32.4868 | 0.3297 | 2.2005 | ZnS |
| 14 | 1.9504 | 0.3874 | 3.2771 | GaAs |
| 15 | -30.91247 | 0.9 | air | asphere |
| 16 | infinity | 1 | air | aperture stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.490501 | -1.05844E-04 | 1.46165E-06 | -3.04986E-07 | 1.34509E-08 |
| 5 | 0 | -1.355E-02 | -2.151E-03 | 3.15E-03 | -1.673E-05 |
| 8 | 0 | -1.85866E-03 | 3.096E-04 | -1.73512E-04 | 4.15521E-05 |
| 9 | 0 | -1.514E-02 | -7.578E-03 | -2.441E-03 | -4.909E-03 |
| 15 | 0 | 6.89014E-03 | -1.90051E-03 | -2.28912E-02 | 2.59118E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| total_length | distance from surface 1 to the exit pupil |  | 8.7998 | mm | 0.002 | printed | Table 5 (OAL) less 0.5 in front of the first lens |
| angular_magnification | angular magnification |  | 1.957 |  | 0.00782848 | printed | Table 5: focal length 3.6696 divided by 1.875 of the ideal lens behind the telescope |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches. The unit is called mm here.
- The magnification is negative in the patent: the image is upside down.
- The table prints the radius of surface 4 as "-2.376S" and once more as -2.3765.
- The table was read by an AI from the text of the patent and traced before it was taken.
