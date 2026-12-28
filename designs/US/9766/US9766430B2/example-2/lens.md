# Miniature camera lens, 6 elements, 5.024 mm, f/2.05

- lens: US9766430B2/example-2
- source: US9766430B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.024
- f_number: 2.05
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
5.024 mm at f/2.05, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.123 | air | stop |
| 2 | 2.18163 | 0.882 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 51.05612 | 0.071 | air | asphere |
| 4 | -40.71619 | 0.3 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 5.40127 | 0.396 | air | asphere |
| 6 | 7.38908 | 0.475 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 23.3413 | 0.673 | air | asphere |
| 8 | -4.2947 | 0.563 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.44968 | 0.058 | air | asphere |
| 10 | -22.13394 | 0.371 | 1.6335 / 23.62 | element 5, asphere |
| 11 | 9.88953 | 0.427 | air | asphere |
| 12 | -25.45971 | 0.728 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 2.38766 | 0.559 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.749293 | -1.0386934E-01 | 2.0120034E+00 | -1.5571106E+01 | 6.0910329E+01 | -1.2487132E+02 | 9.8358616E+01 | 1.0452238E+02 |
| 3 | -5.4523794 | -2.2130549E-04 | -1.2316753E-02 | -1.4084319E-01 | 1.1593832E-01 | 3.7528005E-01 | -5.0853291E-01 | -2.4224539E-01 |
| 4 | -336.32739 | 1.2732964E-04 | -7.7174614E-02 | 1.1090617E-01 | -3.1121812E-02 | -1.4078575E-01 | 4.3273511E-01 | -2.502615E-01 |
| 5 | -20.202039 | -9.3275686E-05 | -1.2886367E-02 | 6.1064582E-02 | -8.5955527E-02 | 1.6188303E-01 | 1.0057438E-01 | -4.5805641E-01 |
| 6 | 13.884788 | -6.03484E-04 | -1.3259379E-01 | 1.8371847E-01 | 1.8551005E-01 | -1.6835399E+00 | 3.0402358E+00 | -1.962703E+00 |
| 7 | 17.174546 | -1.0389996E-03 | -1.3748526E-01 | 2.775733E-01 | 2.2790425E-01 | -2.3964156E+00 | 4.9673871E+00 | -5.0990171E+00 |
| 8 | -165.30053 | -7.9172184E-03 | -3.142396E-01 | 1.3698211E-01 | 1.4308843E+00 | -3.1050338E+00 | 2.9475432E+00 | -1.3456211E+00 |
| 9 | -1.16789934 | -3.2905634E-03 | 1.8919423E-01 | 6.9777054E-02 | -2.9918128E-01 | 3.98044E-03 | 2.9240471E-01 | -1.4062673E-01 |
| 10 | -4.2013726 | 1.0738851E-04 | 3.2391818E-01 | -2.3986868E-01 | -1.1047636E-01 | 1.1329792E-01 | -2.6026529E-04 | -6.2902137E-03 |
| 11 | -6.6426851 | 1.8079474E-03 | 1.0818061E-01 | 7.2937313E-03 | -1.9036334E-01 | 1.2041494E-01 | -2.8404435E-02 | 1.0345774E-02 |
| 12 | -26.64741 | -2.146007E-03 | 8.4603861E-02 | -2.1311305E-01 | 1.4591998E-01 | -8.8406322E-02 | 6.8630722E-02 | -2.6764773E-02 |
| 13 | -4.4503748 | -9.0635983E-04 | -2.6605586E-03 | -9.1885389E-02 | 7.0391885E-02 | -1.348959E-02 | 1.0240234E-03 | -2.5796E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -2.9141641E+02 | 1.5326637E+02 | 2.1394814E+02 | -3.9365644E+02 | 2.7188324E+02 | -9.1935386E+01 | 1.2633563E+01 |
| 3 | 6.3695359E-01 | 8.1217299E-02 | -7.2334815E-01 | 2.3541953E-01 | 4.6111643E-01 | -4.0966083E-01 | 9.8497038E-02 |
| 4 | -2.2187013E-01 | 5.8235586E-03 | 2.5477405E-01 | 1.0655649E-02 | -1.3260154E-01 | 2.9285481E-02 | 6.1335357E-03 |
| 5 | 1.7059439E-01 | 2.2224861E-01 | 4.8254362E-02 | -3.2280396E-01 | 1.1855631E-01 | 6.2823798E-02 | -3.2600961E-02 |
| 6 | -6.4892161E-01 | 1.5205889E+00 | -4.5445833E-01 | -4.0105911E-01 | 4.5611804E-01 | -2.4749296E-01 | 6.4341021E-02 |
| 7 | 2.5458818E+00 | -7.6352798E-02 | -7.4070617E-01 | 5.7737113E-01 | -2.6300755E-01 | 6.7660203E-02 | -6.0627081E-03 |
| 8 | 8.0701527E-02 | 1.9312314E-01 | -2.2325254E-02 | -8.3258165E-02 | 6.1511741E-02 | -1.8910386E-02 | 2.2539253E-03 |
| 9 | -8.4447162E-02 | 7.755231E-02 | 8.8703847E-03 | -2.8789469E-02 | 1.2031619E-02 | -2.0115103E-03 | 1.1016809E-04 |
| 10 | -4.5782437E-03 | -1.6731343E-03 | 2.3329203E-03 | -1.1480866E-04 | -2.5235241E-04 | 6.4605941E-05 | -5.1981616E-06 |
| 11 | 1.2526661E-03 | -6.1838948E-03 | 1.0255563E-03 | 1.3919624E-03 | -6.5436171E-04 | 9.7449319E-05 | -3.8317834E-06 |
| 12 | -2.1425935E-03 | 4.5028733E-03 | -5.457613E-04 | -5.1589094E-04 | 2.2914105E-04 | -3.844507E-05 | 2.4409519E-06 |
| 13 | 6.9806285E-04 | 2.770373E-04 | -7.2266622E-05 | -3.4284397E-05 | 1.4276906E-05 | -1.6783221E-06 | 5.2021243E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.024 | mm | 0.0201 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.126 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
