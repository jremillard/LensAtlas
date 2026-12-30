# Miniature camera lens, 2 elements, 2.895 mm, f/2.8

- lens: US6842295B2/embodiment-4
- source: US6842295B2
- example: Embodiment 4 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.895
- f_number: 2.8
- half_field_deg: 34.5
- wavelength_um: 0.546074
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens formed of
aperture diaphragm and only two lens components". It has 2 elements and 4 aspheric surfaces. The
focal length is 2.895 mm at f/2.8, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 546.1
  nm, first order. At another wavelength λ the path is φ λ / 546.1. A negative C2 focuses.

## System

- Object at infinity.
- Stop: 1 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.6877 | 2 | 1.53331 / 64.6 | element 1, diffractive, asphere |
| 2 | 4.7916 | 0.391 | air | asphere |
| 3 | 1.265 | 2 | 1.53331 / 64.6 | element 2, asphere |
| 4 | -17.9564 | 1.808 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.73911 | -1.96423E-02 | -5.52092E-03 | -1.73933E-02 | 9.10823E-03 |
| 2 | -0.548951 | -1.4553E-01 | 3.29461E-02 | -5.70002E-03 | 3.17682E-04 |
| 3 | -1.130507 | -3.92555E-02 | 1.2895E-02 | -2.83396E-03 | 1.96295E-04 |
| 4 | -0.627965 | 1.70269E-01 | -5.08813E-02 | 5.87775E-03 | -2.64482E-04 |

| surface | C2 |
|---|---|
| 1 | -0.0206683 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.895 | mm | 0.0116 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.808 | mm | 0.01737 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 is a diffractive surface. The patent gives the optical path as C01 Y² λ / (2 π) with C01
  = -237.812; C2 = C01 λ / (2 π) at 546.07 nm. With it the printed focal length and image distance
  follow.
- The cover plate in front of the image (0.50 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
