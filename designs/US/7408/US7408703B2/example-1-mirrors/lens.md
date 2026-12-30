# All-round camera, ring picture over two mirrors

- lens: US7408703B2/example-1-mirrors
- source: US7408703B2
- example: Example 1, table 1 in text.md
- type: camera lens with mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.0
- f_number: 1.94
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a camera that sees the whole half space. Two mirrors throw the light from 30 to 90
degrees off the axis into a small camera lens, which makes a ring-shaped picture. The middle of the
picture comes through lenses in the hole of the second mirror ("lenses" in the next folder). By
Matsushita Electric Industrial Co., Ltd., from the patent "Wide-angle imaging optical system and
wide-angle imaging apparatus surveillance imaging apparatus vehicle-mounted imaging apparatus and
projection apparatus using the wide-angle imaging optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light stays behind a mirror in the material it came from.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 12.687 | -3.68 | mirror |  |
| 2 | even asphere | 24.582 | 3.68 | mirror |  |
| 3 | sphere | infinity | 0.15 | air | stop |
| 4 | sphere | -1.292 | 1.1 | 1.84666 / 23.8 |  |
| 5 | sphere | 1.867 | 1.69 | 1.72916 / 54.7 | cemented |
| 6 | sphere | -3.223 | 0.11 | air |  |
| 7 | sphere | 5.759 | 1.62 | 1.72916 / 54.7 |  |
| 8 | sphere | -6.777 | 0.11 | air |  |
| 9 | even asphere | 3.97 | 1.62 | 1.52404 / 56.4 |  |
| 10 | even asphere | -11.959 | 0.37 | air |  |
| 11 | sphere | infinity | 2 | 1.5168 / 64.2 | plane plate |
| 12 | sphere | infinity | 1.0336 | air |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.577 | 2.8E-05 | 0 | 0 | 0 |
| 2 | -0.478 | -3E-06 | 0 | 0 | 0 |
| 9 | -0.814 | -1.304E-03 | -3.388E-03 | 4.371E-04 | -7.611E-05 |
| 10 | 7.287 | -1.214E-02 | 6.983E-04 | -2.812E-04 | 1.681E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1 | mm | 0.012 | printed | Example 1, table 1 in text.md |
| f12 | focal length of surfaces 1 to 2 (absolute value) | the two mirrors | 34.4 | mm | 0.06 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The mirrors see from 30 to 90 degrees off the axis; nearer to the axis the hole and the second
  mirror are in the way.
- Surface numbers of the patent: a1, a2, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19.
- The image distance is not printed. The paraxial focus of the mirrors lies 1.03 mm, that of the
  lenses 1.05 mm behind the last surface; both make their picture on one sensor.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
