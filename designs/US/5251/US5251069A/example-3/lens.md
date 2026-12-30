# Small lens for an image sensor, 2 elements, 6.01 mm, f/2

- lens: US5251069A/example-3
- source: US5251069A
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.01
- f_number: 2.0
- magnification: -0.02
- wavelength_um: 0.5876
- reading: AI

## Description

A small, fast lens by Asahi Kogaku (Pentax) for an image sensor in a door phone or a similar small
camera: a thick front lens and a weak correcting lens near the image, with the cover glass of the
sensor behind it. 2 elements, 4 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 308.434 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.412 | 5.94 | 1.55000 / 55.0 | element 1, asphere |
| 2 | 14.137 | 0.5 | air | asphere |
| 3 | 2.903 | 1 | 1.55000 / 55.0 | element 2, asphere |
| 4 | 2.527 | 0.5 | air | asphere |
| 5 | infinity | 0.7 | 1.51633 / 64.1 | cover glass |
| 6 | infinity | 0.2219 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.784881 | 1.64109E-03 | 3.4221E-05 | 0 | 0 |
| 2 | -1.26037 | -1.49559E-02 | 2.4646E-03 | 0 | 0 |
| 3 | -0.966747 | -6.56687E-02 | 1.3579E-02 | -4.86677E-04 | -3.01009E-04 |
| 4 | -7.8352 | 4.66273E-04 | -8.00952E-03 | 2.18457E-03 | -1.92248E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | Table 3 in text.md |
| magnification | magnification |  | -0.02 | 1 | 0.0002 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is calculated from the printed magnification, -0.02. The last thickness is the
  paraxial image of the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
