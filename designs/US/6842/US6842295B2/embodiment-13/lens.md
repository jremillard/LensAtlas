# Miniature camera lens, 2 elements, 3.57 mm, f/2.8

- lens: US6842295B2/embodiment-13
- source: US6842295B2
- example: Embodiment 13 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.546074
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens formed of
aperture diaphragm and only two lens components". It has 2 elements and 4 aspheric surfaces. The
focal length is 3.57 mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.20023 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.114 | 1.62454 | 1.510812 / 56 | element 1, asphere |
| 2 | -4.7336 | 0.83316 | air | asphere |
| 3 | 1.8954 | 1.20201 | 1.588198 / 30.3 | element 2, asphere |
| 4 | 1.6914 | 1.462 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.33819 | 0 | -6.19819E-03 | 0 | -4.69325E-02 | 0 | -1.32574E-02 | 1.68264E-02 |
| 2 | -2.33683 | 0 | -1.25998E-01 | 0 | 4.53613E-02 | 0 | -1.9164E-02 | 1.0363E-03 |
| 3 | -0.005503 | -4.4136E-02 | -6.34326E-03 | -1.1134E-01 | 7.67245E-03 | 4.74497E-02 | -2.5846E-02 | 0 |
| 4 | -0.35958 | -5.78488E-04 | -3.55185E-02 | -5.40817E-02 | 2.45232E-03 | 2.14214E-02 | -7.75838E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | Embodiment 13 in text.md |
| bf | paraxial focus from the last surface |  | 1.462 | mm | 0.02142 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The cover plate in front of the image (0.50 mm, index 1.51872) is described in the text and not in
  the table. The printed image distance is the distance without this plate, so it is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
