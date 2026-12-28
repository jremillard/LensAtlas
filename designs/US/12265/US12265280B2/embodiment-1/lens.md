# Miniature camera lens, 7 elements, 6.391 mm, f/1.79

- lens: US12265280B2/embodiment-1
- source: US12265280B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.391
- f_number: 1.79
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 6.391 mm at f/1.79, with a half field
of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.851 | air | stop in the patent, stop |
| 2 | 2.175 | 0.996 | 1.4959 / 81.65 | 1 in the patent, element 1, asphere |
| 3 | 7.287 | 0.241 | air | 2 in the patent, asphere |
| 4 | 12.816 | 0.238 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 7.332 | 0.388 | air | 4 in the patent, asphere |
| 6 | 27.872 | 0.278 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 15.524 | 0.215 | air | 6 in the patent, asphere |
| 8 | 57.289 | 0.407 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | 2202.785 | 0.568 | air | 8 in the patent, asphere |
| 10 | 4.81 | 0.35 | 1.5672 / 37.28 | 9 in the patent, element 5, asphere |
| 11 | 4.428 | 0.467 | air | 10 in the patent, asphere |
| 12 | 3.209 | 0.513 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 17.921 | 0.983 | air | 12 in the patent, asphere |
| 14 | -2.167 | 0.426 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | -56.6 | 0.305 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.515 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73373 | 2.8703E-03 | 2.4333E-02 | -4.8941E-02 | 6.1354E-02 | -4.7201E-02 | 2.27E-02 | -6.6549E-03 |
| 3 | -77.542 | 1.6428E-02 | -1.2384E-02 | 1.136E-02 | -9.2475E-03 | 6.1357E-03 | -2.9891E-03 | 9.5726E-04 |
| 4 | 54.646 | -1.7289E-02 | 2.8489E-02 | -2.6946E-02 | 2.9405E-02 | -2.3237E-02 | 1.2154E-02 | -3.9924E-03 |
| 5 | 18.127 | -1.0071E-02 | 1.628E-02 | -4.7595E-03 | 1.8408E-02 | -3.9028E-02 | 4.2224E-02 | -2.4913E-02 |
| 6 | -15.947 | -4.9106E-02 | 2.3036E-02 | -2.7843E-02 | 2.4503E-02 | -1.6285E-02 | 1.0849E-02 | -6.5517E-03 |
| 7 | -98.999 | -5.2083E-02 | 3.114E-02 | -2.5514E-02 | -5.6455E-03 | 3.5077E-02 | -3.3501E-02 | 1.5429E-02 |
| 8 | -258.64 | -4.71E-02 | 2.3636E-03 | 4.692E-02 | -1.1228E-01 | 1.2246E-01 | -7.5173E-02 | 2.6603E-02 |
| 9 | -435 | -5.5774E-02 | 4.5104E-02 | -5.0392E-02 | 3.5593E-02 | -1.6861E-02 | 5.3708E-03 | -1.1272E-03 |
| 10 | -7.3403 | -8.8171E-02 | 4.2686E-02 | -1.438E-02 | -4.2256E-04 | 1.8812E-03 | -6.4854E-04 | 9.7217E-05 |
| 11 | -15.726 | -1.062E-01 | 4.9346E-02 | -2.178E-02 | 8.0256E-03 | -2.5963E-03 | 6.2583E-04 | -9.2565E-05 |
| 12 | -1.8061 | -1.6416E-02 | -1.3544E-02 | 4.9648E-03 | -1.1881E-03 | 2.0105E-04 | -2.1327E-05 | 1.3265E-06 |
| 13 | 6.2009 | 3.943E-02 | -2.8075E-02 | 8.0681E-03 | -1.429E-03 | 1.628E-04 | -1.1569E-05 | 4.7203E-07 |
| 14 | -2.3574 | -1.0267E-02 | 2.6881E-04 | 1.0463E-03 | -2.3876E-04 | 2.5687E-05 | -1.6026E-06 | 5.9739E-08 |
| 15 | -218.74 | -1.7308E-02 | 3.629E-03 | -5.511E-04 | 3.2176E-05 | 1.8715E-06 | -3.8665E-07 | 2.3149E-08 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.0892E-03 | -7.6473E-05 |
| 3 | -1.748E-04 | 1.3171E-05 |
| 4 | 7.74E-04 | -7.0299E-05 |
| 5 | 7.7352E-03 | -9.7411E-04 |
| 6 | 2.4795E-03 | -3.859E-04 |
| 7 | -3.4974E-03 | 3.0821E-04 |
| 8 | -5.018E-03 | 3.8883E-04 |
| 9 | 1.4475E-04 | -8.5229E-06 |
| 10 | -5.4137E-06 | -7.7429E-09 |
| 11 | 7.2868E-06 | -2.3344E-07 |
| 12 | -4.4235E-08 | 6.1091E-10 |
| 13 | -9.2158E-09 | 4.8214E-11 |
| 14 | -1.2416E-09 | 1.1098E-11 |
| 15 | -6.338E-10 | 6.7393E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.391 | mm | 0.0256 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.856 | mm | 0.0468 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.717 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -52.889 | mm | 0.423 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 109.549 | mm | 0.876 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -146.031 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.064 | mm | 0.0565 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.209 | mm | 0.0337 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5 deg | 6.015 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -26.0274), `f_element3` (calculated -53.4912):
  computed at the patent's 550 nm 'd line', not with the listed d-line indices.
