# Aspheric glass lens for an optical disc, 4.2 mm

- lens: US5087115A/embodiment-4
- source: US5087115A
- example: Fourth embodiment, Table 2, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- wavelength_um: 0.8
- reading: AI

## Description

A single molded glass lens that focuses a laser beam on an optical disc, by Hoya. Both faces are
aspheric. It is thin for its focal length, so it is light and stays well away from the disc.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not print the refractive index. 1.71897 is calculated from the printed focal
  length: all five embodiments give this same number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: not given. Use 4.2. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last two thicknesses put it on the far
  side of the disc cover.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.16184 | 2.5 | 1.71897 | asphere |
| 2 | -44.95415 | 2.0482 | air | asphere |
| 3 | infinity | 1.2 | 1.573 | cover of the disc |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.619731 | 4.73621E-04 | 1.42178E-05 | -4.51559E-06 | -1.48917E-06 |
| 2 | -18.046075 | 1.64425E-03 | -1.91923E-04 | -8.39643E-05 | 1.1932E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.0168 | printed | Fourth embodiment, Table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The cover of the disc is not in the patent. 1.2 mm of plastic (index 1.573), usual at that time,
  is used here: with it the light on the axis comes together with a path difference of 0.01
  wavelengths up to an aperture of 4.2 mm, without it more than 1.3 wavelengths. That proves the
  asphere terms and the index.
- The wavelength is not printed. 0.8 µm is used here, near that of the usual diode lasers.
- The table was read by an AI from the text of the patent and traced before it was taken.
