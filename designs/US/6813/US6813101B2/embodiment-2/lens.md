# Camera lens, 2 elements, 2.89 mm, f/4

- lens: US6813101B2/embodiment-2
- source: US6813101B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 4
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Opitcal Co., Ltd. from the patent "Imaging lens". It has 2 elements and
4 aspheric surfaces. The focal length is 2.89 mm at f/4, with a half field of 31.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses K for 1 + K; its K is reduced by 1 here.
- The aspheric terms of odd order use the distance from the axis, which is never negative.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | -6.2341 | 1.1 | 1.50614 / 56.4 | element 1, asphere |
| 3 | -1.4222 | 0.25 | air | asphere |
| 4 | 10.3042 | 1.1 | 1.50614 / 56.4 | element 2, asphere |
| 5 | infinity | 1.59 | air | asphere |
| 6 | infinity | 0.8 | 1.5168 / 64.2 | cover glass |
| 7 | infinity | 0.01495396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -301 | 0 | -1.4137E-01 | 0 | 1.1724E-01 | 0 | 6.8958E-02 | 0 | 1.7474E-02 |
| 3 | 1.5855 | 0 | 4.1107E-01 | 0 | -4.9092E-01 | 0 | 3.665E-01 | 0 | 1.9335E-01 |
| 4 | -28.6694 | 9.9562E-03 | 5.7773E-01 | -5.5167E-01 | 5.0935E-02 | 8.476E-02 | 1.6604E-02 | 1.8845E-02 | -2.9601E-02 |
| 5 | 299 | -2.332E-02 | 2.1545E-01 | 6.5725E-03 | -1.5041E-01 | 1.1021E-01 | 4.9791E-02 | -4.7642E-02 | -9.7171E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.018 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives a focal length of 2.905 mm; the patent prints 2.89.
- The text repeats f1/f2 = 1.62 of embodiment 1. This table gives 0.17, so that number is a copy and
  is not used.
- K = 300 of surface 5 has no effect, because its radius is infinite.
- The patent prints no image distance. The focus falls 0.015 mm behind the cover glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
