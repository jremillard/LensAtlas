# Infrared telescope with two fields, 7.3 times

- lens: US5933272A/table-1
- source: US5933272A
- example: Table ONE, in text.md
- type: afocal telescope
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10
- reading: AI

## Description

The narrow field of an infrared telescope for 8 to 10 um. It makes an intermediate image, where a
device can limit too strong light. By the US Army.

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
- Stop: surface 11.
- Entrance pupil diameter 139.7.
- Half field: 1.8 degrees.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.9516 | 14.30782 | 3.2771 | GaAs, asphere |
| 2 | 592.4753 | 73.53554 | air |  |
| 3 | 381.3454 | 9.4996 | 3.2771 | GaAs |
| 4 | -1504.544 | 7.24154 | 2.2005 | ZnS |
| 5 | 175.5709 | 69.09054 | air | asphere |
| 6 | -20.60448 | 8.37184 | 3.2771 | GaAs |
| 7 | -21.63318 | 0.3937 | air |  |
| 8 | -825.1647 | 8.37438 | 2.2005 | ZnS |
| 9 | 49.54016 | 9.83996 | 3.2771 | GaAs |
| 10 | -785.1767 | 22.86 | air | asphere |
| 11 | infinity | 25.4 | air | aperture stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.490501 | -6.458997E-09 | 1.382531E-13 | -4.471404E-17 | 3.056665E-21 |
| 5 | 0 | -1.134224E-07 | 2.928413E-11 | -2.543862E-14 | 9.442555E-18 |
| 10 | 0 | 4.204621E-07 | -1.797635E-10 | -3.356082E-12 | 5.888357E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| total_length | distance from surface 1 to the exit pupil |  | 223.515 | mm | 0.05 | printed | Table 4 (OAL) less 0.5 in front of the first lens |
| angular_magnification | angular magnification |  | 7.336 |  | 0.02934208 | printed | Table 4: focal length 13.7541 divided by 1.875 of the ideal lens behind the telescope |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches. Here they are in mm, with the aspheric terms converted too.
- The magnification is negative in the patent: the image is upside down.
- Lenses 11, 14 and others of the wide field are swung out; the table leaves their lines empty but
  keeps the spaces, which are added up here.
- Table 3 prints the curvature of A(3) as -9.03234940. A(8), the same surface, has -0.03234940.
- The table was read by an AI from the text of the patent and traced before it was taken.
