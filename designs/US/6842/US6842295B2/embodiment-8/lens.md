# Miniature camera lens, 2 elements, 4.2 mm, f/2.8

- lens: US6842295B2/embodiment-8
- source: US6842295B2
- example: Embodiment 8 in text.md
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
- Stop: 0.3 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2884 | 1.3145 | 1.51081 / 56 | element 1, asphere |
| 2 | 3.2566 | 0.585 | air | asphere |
| 3 | 1.7641 | 1.2 | 1.51081 / 56 | element 2, asphere |
| 4 | 3.375 | 2.1 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.84304 | 0 | 6.26507E-02 | 0 | -7.19804E-03 | 0 | -2.66734E-03 | 0 | 5.90432E-04 |
| 2 | -0.9835552 | 0 | -4.47957E-02 | 0 | 3.9883E-02 | 0 | 3.52573E-03 | 0 | -3.75426E-03 |
| 3 | -1.660892 | -4.43633E-02 | -1.07778E-02 | 2.91104E-03 | -7.03438E-03 | 3.98854E-06 | 3.41426E-03 | -1.21763E-06 | -4.21151E-04 |
| 4 | -0.607644 | -5.86307E-02 | 3.62928E-02 | 5.23099E-04 | -2.1368E-02 | 5.33612E-05 | 4.45067E-03 | 4.45457E-06 | -3.37268E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.0168 | printed | Embodiment 8 in text.md |
| bf | paraxial focus from the last surface |  | 2.1 | mm | 0.0252 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The cover plate in front of the image (0.50 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
