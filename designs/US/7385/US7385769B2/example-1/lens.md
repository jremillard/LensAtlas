# Close-up lens with a prism, 3 elements, 0.633 mm, f/2.4

- lens: US7385769B2/example-1
- source: US7385769B2
- example: Example 1, in text.md
- type: close-up camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.633
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny wide-angle lens by Olympus Imaging Corp. from the patent "Image forming optical system, and
image pickup apparatus and identification apparatus using the system", for a device that photographs
the veins of a finger in near infrared light (760 to 860 nm) from a few millimeters away. A prism
with curved faces between the lenses turns the light by 90 degrees. The focal length is 0.633 mm at
860 nm and f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.987.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.088 | 1 | 1.78590 / 44.20 | lens 1 |
| 2 | 1.867 | 2.25 | air |  |
| 3 | -2.829 | 2 | 1.52542 / 55.78 | prism, asphere |
| 4 | infinity | 2 | 1.52542 / 55.78 | reflecting face of the prism, unfolded |
| 5 | -5.273 | 1.67 | air |  |
| 6 | infinity | 1.41 | air | stop |
| 7 | 1.876 | 3.63 | 1.52542 / 55.78 | lens 2, asphere |
| 8 | -1.59 | 0.59 | air | asphere |
| 9 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |
| 10 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -5.527 | -1.99081E-03 | 1.35735E-03 | 0 | 0 |
| 7 | -1.132 | 2.10816E-03 | 4.6441E-03 | 0 | 0 |
| 8 | 0.224 | 1.19891E-01 | 6.69058E-02 | -7.04458E-02 | 3.68355E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance | behind the cover glass, object at the printed distance | 0.47 | mm | 0.00188 | printed | last thickness of the lens table |
| f_860nm | focal length | at 860 nm | 0.633 | mm | 0.00253 | printed | FL in the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism turns the light by 90 degrees at a flat mirror face. The table of the patent lists it
  unfolded, and so does this file: the mirror face is a plane surface inside the prism.
- The printed focal length holds for 860 nm. The indices are for the d line and give a focal length
  that is 1 to 3 % shorter.
- The patent prints 25 mm as the maximum object height.
- The table was read by an AI from the text of the patent and traced before it was taken.
