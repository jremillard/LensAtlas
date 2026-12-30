# Normal lens for a simple two-lens camera, f 48.7 mm, F/14.9

- lens: US5960218A/table-7
- source: US5960218A
- example: Table 7 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 48.6854
- f_number: 14.91
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of one plastic element for a curved film, for a cheap film camera with a wide-angle and a
telephoto lens side by side. Mirrors fold the long path of the telephoto lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a wavelength; the Abbe numbers (57.4 for acrylic, 30.9 for
  styrene) are usual values and not from the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18288 from surface 1.
- Stop: surface 1.
- F-number 14.91 (printed).
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | aperture stop |
| 2 | 7.18536633 | 1.5 | 1.4917 / 57.4 |  |
| 3 | 9.56016936 | 43.58238533 | air | asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.112372 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.6854 | mm | 0.195 | printed | Table 7 in text.md |
| length | length from the first lens to the film |  | 45.0824 | mm | 0.01 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the lens is printed without its decimal point as "305238533". The printed length
  of 45.0824 mm gives 3.58238533 mm, so it reads "358" where the text has "305". The space to the
  first mirror surface and 40 mm to the film were added up. The printed 16.6 mm behind the last
  surface belong to the other tables and are not used.
- The film lies about 1.9 mm nearer than the paraxial image of the middle: a compromise, because the
  picture of a single lens is curved.
- The film is bent to a cylinder. Its radius is not printed; the file has a flat image.
- The image height of 21 mm is printed in Tables 6 and 7 (GIH) and fits 35 mm film.
- The patent folds the light with mirrors. They are left out here and their distances are added up;
  the light path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
