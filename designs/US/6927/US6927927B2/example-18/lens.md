# Miniature camera lens, 3 elements, 3.47 mm, f/2.8

- lens: US6927927B2/example-18
- source: US6927927B2
- example: Example 18 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.47 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.928 | 1.028 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 2.31 | 0.478 | air | asphere |
| 3 | infinity | 0.3 | air | stop |
| 4 | 8.421 | 1.304 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.151 | 0.655 | air | asphere |
| 6 | -0.468 | 0.72 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -0.694 | 0.3 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.6153783 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.587E-03 | 2.9663E-03 | -1.2412E-03 | -9.4981E-04 |
| 2 | 0 | -1.1631E-02 | 1.5359E-01 | -3.5362E-01 | 2.2705E-01 |
| 4 | 0 | -1.2407E-01 | 8.7272E-02 | -3.0646E-01 | 2.3712E-01 |
| 5 | 0 | 2.7864E-02 | 6.4946E-02 | -1.3857E-01 | 1.1579E-01 |
| 6 | -0.86199 | 3.6196E-01 | 1.6987E-01 | -1.0315E-01 | 8.1031E-02 |
| 7 | -0.82587 | 1.5173E-01 | 7.2208E-02 | -2.8908E-02 | 7.4165E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0017 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
