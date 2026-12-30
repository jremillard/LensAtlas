# Projection lens with an image inside, 21 elements, 1 mm, f/2.52

- lens: US10871638B2/example-1
- source: US10871638B2
- example: Example 1, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.52
- half_field_deg: 68.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 21 elements with 6 aspheric surfaces. The
focal length is 1 mm at f/2.52, with a half field of 68.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 201 from surface 1.
- Stop: 3.99 behind surface 33, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.9769 | 0.6691 | 1.53158 / 55.08 | asphere |
| 2 | 15.4555 | 1.3989 | air | asphere |
| 3 | 11.7067 | 0.4959 | 1.58913 / 61.13 |  |
| 4 | 5.2679 | 1.0785 | air |  |
| 5 | 8.1056 | 0.3488 | 1.8919 / 37.13 |  |
| 6 | 3.9314 | 1.4795 | air |  |
| 7 | 29.9862 | 0.2726 | 1.72916 / 54.68 |  |
| 8 | 3.2426 | 0.713 | air |  |
| 9 | 3.6171 | 0.3932 | 1.8061 / 40.93 |  |
| 10 | 4.3293 | 0.07 | air |  |
| 11 | 4.7549 | 0.2676 | 1.58313 / 59.37 | asphere |
| 12 | 3.5452 | 1.3453 | air | asphere |
| 13 | infinity | 4.0143 | 1.5168 / 64.20 | plane plate |
| 14 | infinity | 0.9367 | air |  |
| 15 | 7.0465 | 1.6057 | 1.5927 / 35.31 |  |
| 16 | -443.5068 | 0.6654 | air |  |
| 17 | 10.5833 | 2.4724 | 1.497 / 81.54 |  |
| 18 | -3.8937 | 0.004 | air |  |
| 19 | -3.9313 | 0.2169 | 1.72047 / 34.71 |  |
| 20 | -7.1186 | 1.2603 | air |  |
| 21 | 6.7412 | 2.1094 | 1.497 / 81.54 |  |
| 22 | -4.3366 | 0.2309 | 1.84666 / 23.78 |  |
| 23 | -15.2333 | 3.643 | air |  |
| 24 | -5.9692 | 0.6691 | 1.58573 / 59.70 | asphere |
| 25 | -3.2492 | 9.251 | air | asphere |
| 26 | -16.6644 | 1.3956 | 1.8061 / 40.93 |  |
| 27 | -8.147 | 13.8338 | air |  |
| 28 | 25.9261 | 0.4271 | 1.717 / 47.93 |  |
| 29 | 20.496 | 1.476 | air |  |
| 30 | 6491.1739 | 1.1655 | 1.56883 / 56.04 |  |
| 31 | -15.5033 | 11.8249 | air |  |
| 32 | 8.0376 | 0.9065 | 1.59522 / 67.73 |  |
| 33 | 64.3351 | 4.8015 | air |  |
| 34 | 9.1564 | 0.1781 | 1.56732 / 42.82 |  |
| 35 | 3.9216 | 2.5254 | air |  |
| 36 | -3.4904 | 0.1915 | 1.85478 / 24.80 |  |
| 37 | 15.9643 | 0.0041 | air |  |
| 38 | 16.377 | 0.8955 | 1.497 / 81.54 |  |
| 39 | -5.022 | 0.0039 | air |  |
| 40 | 55.2215 | 1.7472 | 1.497 / 81.54 |  |
| 41 | -4.8826 | 3.3856 | air |  |
| 42 | 27.0478 | 0.9444 | 1.92286 / 20.88 |  |
| 43 | -18.7175 | 3.0777 | air |  |
| 44 | infinity | 11.7754 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -16 | 7.80565731E-03 | 1.98877138E-03 | -7.10431147E-04 | 6.00756069E-05 | 7.11298668E-06 | -1.53259138E-06 | 1.00469312E-08 | 1.67665173E-08 | -1.09049559E-09 | -5.72147771E-11 | 9.30758233E-12 | -1.92865588E-13 | -3.42026736E-14 | 2.25968239E-15 |
| 2 | -1.075483618 | 1.96365534E-02 | -2.0563305E-02 | 2.15570486E-02 | -1.54383962E-02 | 7.64509316E-03 | -2.69291901E-03 | 6.87572818E-04 | -1.28696119E-04 | 1.76771431E-05 | -1.76132942E-06 | 1.23807783E-07 | -5.81694159E-09 | 1.63835343E-10 | -2.09037047E-12 |
| 11 | 0 | 0 | -2.94534426E-03 | 0 | 6.68498838E-04 | 0 | -3.0646123E-05 | 0 | 2.32888251E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 2.92683074E-03 | 0 | 2.84021543E-04 | 0 | 3.19906389E-05 | 0 | -9.73315724E-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | -15.999998 | -4.41653919E-03 | 6.70548127E-03 | -2.85767852E-03 | -9.50701994E-05 | 3.47594047E-05 | 4.85004926E-06 | 2.98557925E-06 | -5.16371652E-07 | -3.60149713E-07 | 1.2434422E-07 | 2.77688827E-08 | 2.11874068E-10 | -1.13748773E-10 | 6.52711664E-10 |
| 25 | -3.59178583 | -8.68217255E-03 | 1.72160128E-02 | -3.3164622E-03 | -1.07846865E-03 | 7.051624E-04 | -2.01532053E-04 | 5.96694256E-05 | -9.65655992E-06 | 1.58278701E-07 | -5.74681109E-09 | 8.22157837E-08 | -1.99057331E-08 | 1.86576428E-09 | -1.14845188E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
