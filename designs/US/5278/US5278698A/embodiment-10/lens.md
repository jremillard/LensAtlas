# Projection lens, 5 elements, 46.636 mm, f/4.84

- lens: US5278698A/embodiment-10
- source: US5278698A
- example: Embodiment 10 (Table 12) in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.636
- f_number: 4.84
- magnification: -0.0496
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 5 elements and 2 aspheric surfaces. The focal length is 46.636 mm at f/4.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 898.0341 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7224.178 | 3 | 1.804 / 46.6 | element 1 |
| 2 | 32.012 | 44.86 | air |  |
| 3 | -63.893 | 6 | 1.80518 / 25.4 | element 2 |
| 4 | -44.01 | 86.18 | air |  |
| 5 | 150.514 | 2.5 | 1.76182 / 26.6 | element 3 |
| 6 | 47.562 | 8 | 1.60729 / 59.4 | element 4 |
| 7 | -83.005 | 153.13 | air |  |
| 8 | 52.576 | 6.6 | 1.49176 / 57.4 | element 5, asphere |
| 9 | infinity | 9.850129 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -0.90515 | 2.98403E-06 | 2.62677E-09 |
| 9 | 0 | 2E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface |  | 9.854 | mm | 0.05 | printed | fbh in Table 12 in text.md, less the last two distances |
| f_front | focal length without the condenser | surfaces 1 to 7 | 52.512 | mm | 0.2 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens is an aspheric plastic condenser close to the picture that is projected.
- The object distance is calculated from the printed magnification -0.0496. The picture then lies
  169.580 mm behind surface 7; the patent prints fbh = 169.584.
- The patent prints fh = 45.5 for the focal length with the condenser. The table gives 46.636. The
  image distance follows from the table, so the printed number is doubtful and is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
