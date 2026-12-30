# Projection lens, 6 elements, 46.311 mm, f/4.84

- lens: US5278698A/embodiment-8
- source: US5278698A
- example: Embodiment 8 (Table 8) in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.311
- f_number: 4.84
- magnification: -0.0484
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 6 elements and 2 aspheric surfaces. The focal length is 46.311 mm at f/4.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 912.8285 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.568 | 3 | 1.58913 / 61.2 | element 1 |
| 2 | 32.164 | 10.7 | air |  |
| 3 | -102.457 | 3 | 1.51633 / 64.1 | element 2 |
| 4 | 102.457 | 21.8 | air |  |
| 5 | -131 | 6 | 1.72825 / 28.5 | element 3 |
| 6 | -58 | 95.46 | air |  |
| 7 | 88.2 | 2.5 | 1.72825 / 28.5 | element 4 |
| 8 | 40.4 | 8 | 1.51633 / 64.1 | element 5 |
| 9 | -72.48 | 153.06 | air |  |
| 10 | 56.972 | 6.6 | 1.49176 / 57.4 | element 6, asphere |
| 11 | infinity | 9.848438 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0.3893 | -1.637E-06 | 7.665E-10 |
| 11 | 0 | 2E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface |  | 9.846 | mm | 0.05 | printed | fbh in Table 8 in text.md, less the last two distances |
| f_front | focal length without the condenser | surfaces 1 to 9 | 51.678 | mm | 0.2 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens is an aspheric plastic condenser close to the picture that is projected.
- The object distance is calculated from the printed magnification -0.0484. The picture then lies
  169.508 mm behind surface 9; the patent prints fbh = 169.506.
- The patent prints fh = 45.31 for the focal length with the condenser. The table gives 46.311. So
  the printed number is probably a misprint for 46.310.
- The text of the patent prints "f = -0.0484" at the place of the magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
