# Miniature camera lens, 2 elements, 3.62 mm, f/2.8

- lens: US6842295B2/embodiment-11
- source: US6842295B2
- example: Embodiment 11 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.546074
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens formed of
aperture diaphragm and only two lens components". It has 2 elements and 4 aspheric surfaces. The
focal length is 3.62 mm at f/2.8, with a half field of 31 degrees.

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
- Stop: 0.98192 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1182 | 1.2 | 1.510812 / 56 | element 1, diffractive, asphere |
| 2 | 2.4293 | 0.46898 | air | asphere |
| 3 | 1.2044 | 1.2 | 1.510812 / 56 | element 2, asphere |
| 4 | 3.2136 | 2.034 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.19449 | -8.44727E-03 | 2.2741E-02 | -1.27301E-02 | 2.32699E-03 |
| 2 | -1.958202 | -1.9361E-01 | 7.49286E-02 | -2.07462E-02 | 2.5603E-03 |
| 3 | -2.19366 | 2.34717E-03 | -1.5213E-02 | -1.10925E-02 | 2.83169E-03 |
| 4 | 0.01569 | 1.25562E-01 | -1.12639E-01 | 2.97641E-02 | -2.74154E-03 |

| surface | C2 |
|---|---|
| 1 | -0.0099482 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | Embodiment 11 in text.md |
| bf | paraxial focus from the last surface |  | 2.034 | mm | 0.02172 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 is a diffractive surface. The patent gives the optical path as C01 Y² λ / (2 π) with C01
  = -114.465; C2 = C01 λ / (2 π) at 546.07 nm. With it the printed focal length and image distance
  follow.
- The cover plate in front of the image (0.50 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
