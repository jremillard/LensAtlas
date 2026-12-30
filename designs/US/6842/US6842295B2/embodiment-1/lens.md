# Miniature camera lens, 2 elements, 2.45 mm, f/2.8

- lens: US6842295B2/embodiment-1
- source: US6842295B2
- example: Embodiment 1 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.45
- f_number: 2.8
- half_field_deg: 33.5
- wavelength_um: 0.546074
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens formed of
aperture diaphragm and only two lens components". It has 2 elements and 4 aspheric surfaces. The
focal length is 2.45 mm at f/2.8, with a half field of 33.5 degrees.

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
- Half field: 33.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.7118 | 0.7 | 1.52876 / 51 | element 1, asphere |
| 2 | -1.1771 | 0.2 | air | asphere |
| 3 | 1.0546 | 0.7 | 1.49227 / 57.5 | element 2, asphere |
| 4 | 1.2151 | 1.872 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.46236 | 3.16167E-02 | -3.14787E-02 | -5.8757E-01 | -2.21697E+00 |
| 2 | 0.84382 | -1.55226E-02 | -9.66662E-02 | 7.29696E-02 | 0 |
| 3 | -0.769863 | 1.85719E-02 | -4.17506E-02 | -4.83449E-03 | 0 |
| 4 | 0.0837 | 2.1092E-01 | -1.72799E-01 | -4.54405E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.45 | mm | 0.0098 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.872 | mm | 0.0147 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The cover plate in front of the image (0.35 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
