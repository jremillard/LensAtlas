# Miniature camera lens, 2 elements, 2.9 mm, f/2.8

- lens: US6842295B2/embodiment-2
- source: US6842295B2
- example: Embodiment 2 in text.md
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
- Stop: 1 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.1504 | 2 | 1.52876 / 51 | element 1, asphere |
| 2 | 9.9568 | 0.5251 | air | asphere |
| 3 | 1.2576 | 1.6 | 1.52876 / 51 | element 2, asphere |
| 4 | 13.1487 | 1.98 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.73914 | -1.61356E-02 | -5.66824E-03 | -2.00846E-02 | 8.20392E-03 |
| 2 | -0.549064 | -1.44417E-01 | 3.2051E-02 | -4.39887E-03 | -3.1744E-05 |
| 3 | -1.0235265 | -3.63811E-02 | 1.27095E-02 | -3.60835E-03 | 2.90231E-04 |
| 4 | -0.627982 | 1.62654E-01 | -5.28833E-02 | 6.10245E-03 | -2.48354E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.0116 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.98 | mm | 0.0174 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The cover plate in front of the image (0.50 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
