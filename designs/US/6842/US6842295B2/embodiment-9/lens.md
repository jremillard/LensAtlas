# Miniature camera lens, 2 elements, 4.2 mm, f/2.8

- lens: US6842295B2/embodiment-9
- source: US6842295B2
- example: Embodiment 9 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.8
- half_field_deg: 34.5
- wavelength_um: 0.546074
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens formed of
aperture diaphragm and only two lens components". It has 2 elements and 4 aspheric surfaces. The
focal length is 4.2 mm at f/2.8, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.2 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8735 | 1.2083 | 1.51081 / 56 | element 1, asphere |
| 2 | 3.6085 | 0.4602 | air | asphere |
| 3 | 1.7947 | 1 | 1.51081 / 56 | element 2, asphere |
| 4 | 1.905 | 1.96112 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.06047 | 0 | 7.15253E-02 | 0 | -9.28424E-03 | 0 | 3.73723E-03 | 0 | -2.22709E-04 |
| 2 | -1.267306 | 0 | -9.56477E-02 | 0 | 7.80424E-02 | 0 | 1.45746E-02 | 0 | -5.55543E-03 |
| 3 | -0.9248751 | -1.19134E-01 | -6.461E-02 | -9.537E-03 | -8.58963E-03 | -1.54465E-04 | 3.39927E-03 | -2.62721E-06 | -4.21151E-04 |
| 4 | -0.086026 | -1.76537E-01 | 4.21846E-02 | -4.7473E-04 | -2.1658E-02 | 1.25086E-05 | 4.44663E-03 | 4.24984E-06 | -3.37243E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.0168 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1.907 for the image distance (and 4.775 for the whole length, which fits it).
  The paraxial focus of the printed numbers is at 1.961, the focal length is as printed. It is not
  told whether 1.907 is the place of best sharpness or whether one of the printed numbers is wrong.
- The cover plate in front of the image (0.50 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
