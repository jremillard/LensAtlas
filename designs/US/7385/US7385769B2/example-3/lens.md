# Close-up lens with a prism, 5 elements, 0.719 mm, f/2.4

- lens: US7385769B2/example-3
- source: US7385769B2
- example: Example 3, in text.md
- type: close-up camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.719
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny wide-angle lens by Olympus Imaging Corp. from the patent "Image forming optical system, and
image pickup apparatus and identification apparatus using the system", for a device that photographs
the veins of a finger in near infrared light (760 to 860 nm) from a few millimeters away. A prism
with curved faces between the lenses turns the light by 90 degrees. The focal length is 0.719 mm at
860 nm and f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.902.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.144 | 1 | 1.78590 / 44.20 | lens 1 |
| 2 | 1.728 | 1.5 | air |  |
| 3 | 12.292 | 1 | 1.60311 / 60.64 | lens 2 |
| 4 | 1.908 | 0.9 | air |  |
| 5 | -8.165 | 1.3 | 1.60311 / 60.64 | prism |
| 6 | infinity | 1.3 | 1.60311 / 60.64 | reflecting face of the prism, unfolded |
| 7 | -7.453 | 0.2 | air |  |
| 8 | infinity | 0.68 | air | stop |
| 9 | 5.599 | 1.87 | 1.60311 / 60.64 | lens 3 |
| 10 | -9.083 | 0.81 | air |  |
| 11 | 2.47 | 1.5 | 1.52542 / 55.78 | lens 4, asphere |
| 12 | -4.657 | 1.57 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.14 | cover glass |
| 14 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -7.62116E-03 | -2.23578E-04 | 8.68256E-04 | -1.98761E-04 |
| 12 | 0 | 1.6986E-02 | -1.51621E-03 | 1.92114E-03 | -3.7334E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance | behind the cover glass, object at the printed distance | 0.45 | mm | 0.0018 | printed | last thickness of the lens table |
| f_860nm | focal length | at 860 nm | 0.719 | mm | 0.00288 | printed | FL in the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prism turns the light by 90 degrees at a flat mirror face. The table of the patent lists it
  unfolded, and so does this file: the mirror face is a plane surface inside the prism.
- The printed focal length holds for 860 nm. The indices are for the d line and give a focal length
  that is 1 to 3 % shorter.
- The patent prints 25 mm as the maximum object height.
- The table was read by an AI from the text of the patent and traced before it was taken.
