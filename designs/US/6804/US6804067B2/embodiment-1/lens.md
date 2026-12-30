# Camera lens, 4 elements, 3.59 mm, f/3.5

- lens: US6804067B2/embodiment-1
- source: US6804067B2
- example: Embodiment 1 (tables 1 and 2) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 3.5
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 3.59 mm at f/3.5, with a half field of 32.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.425 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3062 | 1.3 | 1.68893 / 31.1 | element 1 |
| 2 | infinity | 0.85 | air |  |
| 3 | -1.254 | 1.1 | 1.4902 / 57.5 | element 2, asphere |
| 4 | -1.45 | 0.1 | air | asphere |
| 5 | 1.5033 | 1.05 | 1.4902 / 57.5 | element 3, asphere |
| 6 | 1.8025 | 1.56 | air | asphere |
| 7 | infinity | 0.5 | 1.5168 / 64.2 | element 4 |
| 8 | infinity | -0.004610766 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.7802 | -1.4974E-01 | -1.159E-02 | -1.3037E-02 | 8.8731E-05 |
| 4 | -0.06596 | -3.2637E-02 | 2.4875E-02 | -8.7377E-03 | 2.4213E-03 |
| 5 | -4.1139 | 4.0233E-02 | -1.4737E-02 | 3.4665E-03 | -3.9192E-04 |
| 6 | -0.82795 | -2.3273E-02 | 1.3381E-04 | 9.871E-04 | -2.3275E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | Embodiment 1 (tables 1 and 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 + K. The table below has K.
- The patent prints 1.4974E-1 for A4 of surface 3. The minus sign is lost: with it the light over
  the whole field is sharp to 0.002 mm, as printed it is spread over 0.04 mm. Embodiment 2 has
  -1.3996E-1 there.
- Stop: the text puts it between the first and the second lens and gives no distance.
- The back of the last plate is the image plane, within 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
