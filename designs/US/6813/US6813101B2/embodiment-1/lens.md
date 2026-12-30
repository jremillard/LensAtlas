# Camera lens, 2 elements, 2.75 mm, f/4

- lens: US6813101B2/embodiment-1
- source: US6813101B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 4
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Opitcal Co., Ltd. from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 2.75 mm at f/4, with a half field of 31.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses K for 1 + K; its K is reduced by 1 here.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | stop |
| 2 | -1.4813 | 1.1 | 1.50614 / 56.4 | element 1, asphere |
| 3 | -1.3948 | 0.1 | air | asphere |
| 4 | 1.2881 | 1.1 | 1.50614 / 56.4 | element 2, asphere |
| 5 | 1.7046 | 1.67 | air | asphere |
| 6 | infinity | 0.8 | 1.5168 / 64.2 | cover glass |
| 7 | infinity | 0.02616499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -9.345 | -3.1124E-01 | -1.1619E-02 | 6.0955E-02 | 2.0131E-02 |
| 3 | 0.0557 | -7.0484E-04 | -9.738E-03 | -2.6776E-02 | -7.5055E-03 |
| 4 | -0.70686 | 2.7421E-02 | -2.0416E-02 | 2.0119E-02 | -5.3439E-03 |
| 5 | -0.84507 | 1.2355E-01 | 1.5674E-02 | 1.2923E-02 | 3.3139E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.028 | printed | Embodiment 1 in text.md |
| f1_f2 | focal length of surfaces 2 to 3 divided by that of 4 to 5 |  | 1.62 |  | 0.01 | printed | text.md, Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives a focal length of 2.775 mm; the patent prints 2.75, so that value is doubtful. The
  printed ratio of the two lenses, f1/f2 = 1.62, follows (1.622).
- The patent prints no image distance. The focus falls 0.026 mm behind the cover glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
