# Miniature camera lens, 2 elements, 2.537 mm, f/2.9

- lens: US6927927B2/example-25
- source: US6927927B2
- example: Example 25 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.537
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 2.537 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 0.957 | 0.7 | 1.53048 / 55.72 | element 1, asphere |
| 3 | 1.385 | 0.513 | air | asphere |
| 4 | 1.715 | 0.755 | 1.53048 / 55.72 | element 2, asphere |
| 5 | 3.245 | 0.2 | air | asphere |
| 6 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.4436099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.0202 | 9.6112E-01 | -1.6643E+00 | 2.6598E+00 | -1.7468E+00 |
| 3 | 0 | -1.1476E-01 | 1.9645E+00 | -5.4091E+00 | 8.5369E+00 |
| 4 | 0 | -2.0459E-01 | -1.5755E-01 | 3.9537E-01 | -2.9209E-01 |
| 5 | 0 | 1.0628E-02 | -2.3532E-01 | 1.9577E-01 | -6.737E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.537 | mm | 0.0101 | printed | Example 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints focal length / largest image height = 1.69, so the picture reaches about 1.5 mm
  from the axis.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.00073 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
