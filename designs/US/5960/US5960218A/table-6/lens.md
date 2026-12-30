# Wide-angle lens for a simple two-lens camera, f 31.7 mm, F/17.1

- lens: US5960218A/table-6
- source: US5960218A
- example: Table 6 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.6933
- f_number: 17.11
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens of one plastic element, for a cheap film camera with a wide-angle and a telephoto
lens side by side. Mirrors fold the long path of the telephoto lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a wavelength; the Abbe numbers (57.4 for acrylic, 30.9 for
  styrene) are usual values and not from the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 17.11 (printed).
- Field: image heights up to 21.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | aperture stop |
| 2 | 4.36669218 | 0.9 | 1.49175 / 57.4 |  |
| 3 | 5.65422512 | 26.2971 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0.874268 | -3.37205E-04 | -3.23086E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.6933 | mm | 0.127 | printed | Table 6 in text.md |
| length | length from the first lens to the film |  | 27.1971 | mm | 0.01 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the space from the lens to the film as 1 + 25.5 mm, but the printed length of
  27.1971 mm needs 26.2971 mm. The length was used.
- The row of 16.6 mm behind the last surface belongs to the other tables; the printed back distance
  is 0.
- The film lies about 3 mm nearer than the paraxial image of the middle: a compromise, because the
  picture of a single lens is curved.
- The image height of 21 mm is printed in Tables 6 and 7 (GIH) and fits 35 mm film.
- The patent folds the light with mirrors. They are left out here and their distances are added up;
  the light path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The sister patent US6101334A prints the same tables; its Table 6 gives the conic constant as
  -8.74268E-01 and names surface 2 instead of 3. The version of this patent is used here, but which
  of the two is right is not certain: both give the printed focal length, and both leave the film
  nearer than the focus. The other tables are filed under US6101334A.
