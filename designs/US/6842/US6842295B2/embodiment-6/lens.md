# Miniature camera lens, 2 elements, 2.9 mm, f/2.8

- lens: US6842295B2/embodiment-6
- source: US6842295B2
- example: Embodiment 6 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.8
- half_field_deg: 34.5
- wavelength_um: 0.546074
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens formed of
aperture diaphragm and only two lens components". It has 2 elements and 4 aspheric surfaces. The
focal length is 2.9 mm at f/2.8, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.8 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.2013 | 1.5 | 1.52876 / 51 | element 1, asphere |
| 2 | 2.1137 | 0.173 | air | asphere |
| 3 | 1.1479 | 1.8 | 1.52876 / 51 | element 2, asphere |
| 4 | -4.3873 | 1.963 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.73781 | 5.29184E-03 | -1.30161E-03 | 1.82677E-03 | -8.21953E-03 |
| 2 | -0.750593 | -1.69505E-01 | 2.71991E-02 | 3.06687E-04 | -1.13938E-03 |
| 3 | -1.293041 | -4.44795E-02 | 1.09101E-02 | -9.58117E-04 | -3.54885E-04 |
| 4 | -0.629278 | 1.91238E-01 | -7.06007E-02 | 1.05705E-02 | -6.37682E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.0116 | printed | Embodiment 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.963 | mm | 0.0174 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The cover plate in front of the image (0.50 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
