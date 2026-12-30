# Document scanner lens, 3 elements, 100 mm

- lens: US6624953B2/embodiment-3
- source: US6624953B2
- example: Embodiment 3 in text.md
- type: document scanner lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- magnification: 0.19
- wavelength_um: 0.5876
- reading: AI

## Description

A document scanner lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens". It has
3 elements and 4 aspheric surfaces. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic term with K = 1 for a sphere. K here is the usual conic constant.

## System

- Object at a distance of 616.7 from surface 1.
- Stop: surface 5.
- F-number 7.13 (effective, on the side of the image).
- Half field: 23.3 degrees.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.61 | 13.36 | 1.7802 / 50.3 | element 1 |
| 2 | 280.1 | 0.13 | air |  |
| 3 | 346.67 | 5.52 | 1.5882 / 30.3 | element 2, asphere |
| 4 | 22.66 | 6.71 | air | asphere |
| 5 | infinity | 0.82 | air | stop |
| 6 | -59.76 | 13.59 | 1.4923 / 57.5 | element 3, asphere |
| 7 | -29.9 | 91.60208 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 8.964586E-07 | -1.044664E-09 |
| 4 | 0 | 7.495504E-06 | 2.095095E-08 |
| 6 | 0 | -1.259628E-05 | -3.020963E-08 |
| 7 | 0 | -6.511991E-06 | -3.239343E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| m | magnification |  | -0.19 |  | 0.00095 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance was calculated from the printed magnification of 0.190.
- The printed values of conditions 5 and 6 do not follow from the table. They seem to belong to
  another scale. The last printed distance of 5.00 is not explained.
- The table was read by an AI from the text of the patent and traced before it was taken.
