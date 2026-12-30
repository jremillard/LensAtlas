# Dot projector lens, 4 lenses, 4.47 mm

- lens: US10969565B2/example-5
- source: US10969565B2
- example: Example 5, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.47
- wavelength_um: 0.94
- reading: AI

## Description

A small infrared projection lens for phones, by Zhejiang Sunny Optical, from the patent "Projection
lens assembly". It throws the pattern of a flat laser chip on the scene for depth sensing. The table
starts at the laser chip; the light leaves the lens nearly parallel. All lens faces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength of the laser, near 0.94 um, partly calculated, see
  Notes. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.492 from surface 1.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8305 | 0.553 | 1.6337 / 20.4 | asphere |
| 2 | 3.9866 | 0.6475 | air | asphere |
| 3 | -0.6444 | 0.22 | 1.6337 / 20.4 | asphere |
| 4 | 1.4113 | 0.4494 | air | asphere |
| 5 | -1.7664 | 0.3882 | 1.616 / 23.5 | asphere |
| 6 | -1.4512 | 0.0604 | air | asphere |
| 7 | -2.3269 | 0.5215 | 1.6337 / 20.4 | asphere |
| 8 | -0.9555 | -0.4256 | air | asphere |
| 9 | infinity | infinity | air | stop |

Materials are index / Abbe number: the index near 0.94 um and the printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.7436 | 3.668E-01 | -3.6954E-01 | -1.8866E-01 | 5.9421E+00 | -8.9292E+00 | 0 | 0 |
| 2 | 0 | 1.6699E-01 | 1.8126E+00 | -2.5869E+01 | 1.8203E+02 | -6.4777E+02 | 1.0744E+03 | -6.7169E+02 |
| 3 | 0 | 1.1579E+00 | -1.5512E+01 | 3.0118E+02 | -9.6116E+03 | 1.4343E+05 | -1.0553E+06 | 3.0382E+06 |
| 4 | -116.051 | 7.4835E+00 | -1.0085E+02 | 1.7141E+03 | -2.2154E+04 | 1.7805E+05 | -7.8965E+05 | 1.4717E+06 |
| 5 | -60 | -1.191E+00 | 1.2392E+01 | -6.2949E+01 | 2.0999E+02 | -4.3731E+02 | 5.2803E+02 | -2.9109E+02 |
| 6 | 2.874 | -2.0113E+00 | 1.4239E+01 | -4.5196E+01 | 5.9416E+01 | 2.3048E+01 | -1.1793E+02 | 7.6403E+01 |
| 7 | 9.3918 | -2.1286E+00 | 1.4956E+01 | -5.9598E+01 | 1.3375E+02 | -1.6367E+02 | 8.9599E+01 | 1.338E+00 |
| 8 | 0.2093 | -7.584E-02 | 4.9683E-01 | -1.7375E-01 | -6.0831E+00 | 2.3009E+01 | -3.3952E+01 | 1.8892E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.058 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the table prints 1.66, 1.64 as indices, which are those at the d line. The printed
  focal lengths of the single lenses do not fit these. They need 1.634 for 1.66, 1.616 for 1.64, the
  indices of the same plastics near 0.94 um, which the other examples of the patent print. These
  calculated indices are used here.
- The patent prints the indices with two decimals only. The other indices are kept as printed. For
  that reason focal lengths are up to 1 % off and the lens is sharpest with the light source 0.028
  mm closer to the first surface than printed. With indices calculated from the printed focal
  lengths of the single lenses (1.6337, 1.6340, 1.6162, 1.6336) the difference is -0.026 mm.
- The patent prints no numerical aperture for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
