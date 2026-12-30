# Lens of a fax machine or scanner with a diffractive face, 2 elements, 25.4 mm, f/5

- lens: US6147816A/embodiment-4
- source: US6147816A
- example: Embodiment 4
- type: scanner lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 25.4
- f_number: 5
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: AI

## Description

Two lenses only that picture a page on a line sensor at about a ninth of its size. The first is
plastic, and its hollow back carries fine rings that take away the color fringes. From the patent
"Image-reading lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 243.601 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4544 | 4.49997 | 1.52628 / 56.0 | plastic, asphere |
| 2 | 4.6089 | 2.80413 | air | diffractive, asphere |
| 3 | infinity | 4.00002 | air | stop |
| 4 | -10.5217 | 3.15904 | 1.713 / 53.9 |  |
| 5 | -7.3078 | 1 | air |  |
| 6 | infinity | 0.7 | 1.517564 / 64.0 | cover glass |
| 7 | infinity | 17.915 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1716661 | -2.845409E-05 | -3.015887E-07 | -1.084306E-08 | -2.254612E-10 |
| 2 | 1.352029 | -2.9024227E-04 | -7.490463E-07 | -1.5292866E-09 | 3.6174957E-10 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -1.451328009878E-03 | -1.603941779735E-06 | 7.522244279691E-14 | 4.120941631619E-15 | 1.338841773667E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.4 | mm | 0.3 | printed | foot of Table 7 |
| m | magnification |  | -0.112 |  | 0.0005 | printed | foot of Table 7 |
| f_2 | focal length of surfaces 4 to 5 |  | 23.52 | mm | 0.25 | printed | foot of Table 7, f/f2 = 1.08 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distances to the object and the image are not printed. They are calculated from the printed
  magnification of -0.112.
- The table gives a focal length of 25.60 mm, 0.8 % more than the printed 25.4. The picture is sharp
  over the whole field, and f/f2 is 1.075 (printed 1.08), so no single number is suspected.
- K: the equation of the patent has 1 - K C² Y², so the printed K = 1.1716661 and 2.3520290 are 1
  more than the usual conic constant.
- Phase: the patent prints B1 to B5 in radians. They are multiplied with 0.587562 um / 2π here.
- Embodiments 1, 2, 3 and 5 are left out: with the printed numbers the light does not come together
  (1, 2, 5) or the focal length is 4.5 % off (3). In Embodiment 5 the picture would be sharp with
  1.7121517 for the first K, which is printed as 1.1721517; this is likely but not certain.
- The table was read by an AI from the text of the patent and traced before it was taken.
