# Projection lens, 6 elements, 46.945 mm, f/4.77

- lens: US5278698A/embodiment-9
- source: US5278698A
- example: Embodiment 9 (Table 10) in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 46.945
- f_number: 4.77
- magnification: -0.0496
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Magnifying projecting
lens". It has 6 elements and 2 aspheric surfaces. The focal length is 46.945 mm at f/4.77.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 900.8693 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.766 | 3 | 1.58913 / 61.2 | element 1 |
| 2 | 32.103 | 12.09 | air |  |
| 3 | -667.538 | 3 | 1.58913 / 61.2 | element 2 |
| 4 | 54.394 | 40.88 | air |  |
| 5 | -205.716 | 6 | 1.76182 / 26.6 | element 3 |
| 6 | -74.954 | 73.93 | air |  |
| 7 | 137.584 | 2.5 | 1.76182 / 26.6 | element 4 |
| 8 | 46.04 | 8 | 1.58913 / 61.2 | element 5 |
| 9 | -77.527 | 152.6 | air |  |
| 10 | 56.608 | 6.6 | 1.49176 / 57.4 | element 6, asphere |
| 11 | infinity | 9.858663 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -7.34176 | 2.79222E-06 | -2.28823E-10 |
| 11 | 0 | 2E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface |  | 9.851 | mm | 0.05 | printed | fbh in Table 10 in text.md, less the last two distances |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last lens is an aspheric plastic condenser close to the picture that is projected.
- The object distance is calculated from the printed magnification -0.0496. The picture then lies
  169.059 mm behind surface 9; the patent prints fbh = 169.051.
- The patent prints fh = 48.15 for the focal length with the condenser. The table gives 46.945. The
  image distance follows from the table, so the printed number is doubtful and is not compared.
- The patent prints f = 54.967 for the focal length without the condenser; the table gives 52.385.
  No single misprint explains the difference.
- The table was read by an AI from the text of the patent and traced before it was taken.
