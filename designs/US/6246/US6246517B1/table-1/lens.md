# Near infrared lens, 4 elements, 28 mm, f/1.8

- lens: US6246517B1/table-1
- source: US6246517B1
- example: TABLE 1 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.0
- f_number: 1.8
- half_field_deg: 15
- wavelength_um: 2.2
- reading: AI

## Description

A lens for near infrared cameras (1.5 to 2.55 um) by the US Army. It is a triplet whose middle lens
is split in two. The front lens is sapphire, which stands sand and acid rain, the two negative
lenses are fused silica, and the last is zinc sulfide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 2.2 um, the reference wavelength of the patent. These are the known indices
  of the materials, not printed in the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 15.5556.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.1193 | 5 | 1.73339 | element 1, sapphire |
| 2 | infinity | 1.3163 | air |  |
| 3 | -43.5132 | 2.8056 | 1.43501 | element 2, fused silica |
| 4 | 32.117 | 0 | air |  |
| 5 | infinity | 1.8945 | air | stop |
| 6 | -30 | 1.6 | 1.43501 | element 3, fused silica |
| 7 | 30 | 5.4855 | air |  |
| 8 | 45.4072 | 3 | 2.26262 | element 4, zinc sulfide |
| 9 | -46.2451269198 | 23.6181 | air | conic, to the image, asphere |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 9 | -8.649994 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.03 | printed | first order data in text.md |
| bf | paraxial focus from the last surface |  | 23.6181 | mm | 0.03 | printed | first order data in text.md |
| ffl | distance of the front focus from surface 1 |  | -11.16 | mm | 0.02 | printed | first order data in text.md |
| entrance_pupil | distance of the entrance pupil behind surface 1 |  | 7.5919 | mm | 0.005 | printed | first order data in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The curvature of the last surface is printed as 0.0216239 without a sign. It is negative: the text
  calls the lens double convex, and only then the printed focal length and image distance follow.
- The stop stands directly behind the second lens. Its diameter, 13.0495 mm, is the one printed for
  the rear face of that lens, and the printed total length of 21.1018 mm leaves no space between
  them.
- The table calls the first lens 12, the text calls it 11.
- The first surface with the radius 0.1 x 10^21 is flat.
- The table was read by an AI from the text of the patent and traced before it was taken.
