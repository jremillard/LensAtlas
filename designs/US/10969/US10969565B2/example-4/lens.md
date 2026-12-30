# Dot projector lens, 4 lenses, 4.49 mm

- lens: US10969565B2/example-4
- source: US10969565B2
- example: Example 4, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.49
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Zhejiang Sunny Optical, from the patent "Projection
lens assembly". It throws the pattern of a flat laser chip on the scene for depth sensing. The table
starts at the laser chip; the light leaves the lens nearly parallel. 6 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength of the laser, near 0.94 um, partly calculated, see
  Notes. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.47 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8791 | 0.5585 | 1.6337 / 20.4 | asphere |
| 2 | 2.5988 | 0.7737 | air | asphere |
| 3 | -0.6775 | 0.28 | 1.6337 / 20.4 | asphere |
| 4 | 1.3727 | 0.3675 | air | asphere |
| 5 | -2.6756 | 0.2919 | 1.616 / 23.5 | asphere |
| 6 | -1.7849 | 0.05 | air | asphere |
| 7 | -2.2406 | 0.5082 | 1.82 / 23.8 |  |
| 8 | -1.0173 | -0.3912 | air |  |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0414 | 5.919E-01 | -9.5682E-01 | 1.5246E+00 | 1.4408E+00 | -1.8549E+00 | 0 | 0 |
| 2 | 0 | 6.7315E-01 | 5.7754E+00 | -6.1253E+01 | 4.1049E+02 | -1.2852E+03 | 1.8107E+03 | -9.4551E+02 |
| 3 | 0 | -6.143E-02 | -1.4837E+01 | 5.608E+02 | -1.2459E+04 | 1.4614E+05 | -8.9912E+05 | 2.247E+06 |
| 4 | -27.1896 | 1.7728E+00 | -7.6106E+00 | 9.03E+01 | -1.097E+03 | 8.7712E+03 | -3.8775E+04 | 7.1022E+04 |
| 5 | -60 | -3.5555E-01 | 8.0956E-01 | 8.4511E+00 | -7.633E+01 | 3.0721E+02 | -5.9416E+02 | 4.4787E+02 |
| 6 | 4.2188 | 1.4957E-01 | -7.123E-02 | 2.7423E+00 | -1.248E+01 | 3.4176E+01 | -4.7353E+01 | 2.8473E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.49 | mm | 0.058 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints 1.66, 1.64 as indices, which are those at the d line. The printed
  focal lengths of the single lenses do not fit these. They need 1.634 for 1.66, 1.616 for 1.64, the
  indices of the same plastics near 0.94 um, which the other examples of the patent print. These
  calculated indices are used here.
- The patent prints the indices with two decimals only. The other indices are kept as printed. For
  that reason focal lengths are up to 1 % off and the lens is sharpest with the light source 0.118
  mm closer to the first surface than printed. With indices calculated from the printed focal
  lengths of the single lenses (1.6343, 1.6335, 1.6158, 1.8177) the difference is -0.080 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
